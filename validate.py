from pathlib import Path
from copy import deepcopy
from types import SimpleNamespace
import json, sys, yaml, re
from jsonschema import Draft202012Validator, FormatChecker

root = Path(__file__).resolve().parent
errors = []
config = yaml.safe_load((root / 'bblocks-config.yaml').read_text(encoding='utf-8'))
prefix = config['identifier-prefix']
blocks = {}
schemas = {}
imported_schemas = {'ogc.api.sta.Observation': yaml.safe_load((root/'vendor/bblocks-sta/Observation/schema.yaml').read_text(encoding='utf-8'))}
for b in root.glob('_sources/**/bblock.json'):
    try:
        meta = json.loads(b.read_text(encoding='utf-8'))
    except Exception as e:
        errors.append(f'{b}: ongeldige JSON: {e}'); continue
    required = ['name','abstract','status','dateTimeAddition','itemClass','version','dateOfLastChange','scope','tags']
    missing = [k for k in required if k not in meta]
    if missing: errors.append(f'{b}: ontbrekend {missing}')
    rel = b.parent.relative_to(root / '_sources')
    blocks[prefix + '.'.join(rel.parts)] = b.parent
for y in root.glob('_sources/**/schema.yaml'):
    try:
        schema = yaml.safe_load(y.read_text(encoding='utf-8'))
        Draft202012Validator.check_schema(schema)
    except Exception as e:
        errors.append(f'{y}: ongeldig schema: {e}'); continue
    rel = y.parent.relative_to(root / '_sources')
    schemas[prefix + '.'.join(rel.parts)] = schema
    refs = []
    def walk(x):
        if isinstance(x, dict):
            if isinstance(x.get('$ref'), str) and x['$ref'].startswith('bblocks://'):
                refs.append(x['$ref'][10:])
            for v in x.values(): walk(v)
        elif isinstance(x, list):
            for v in x: walk(v)
    walk(schema)
    for ref in refs:
        if ref not in blocks and ref not in imported_schemas: errors.append(f'{y}: bblocks-ref niet gevonden: {ref}')

def resolve_local_refs(node, stack=()):
    if isinstance(node, dict):
        ref = node.get('$ref')
        if isinstance(ref, str) and ref.startswith('bblocks://'):
            block_id = ref[10:]
            if block_id in stack: raise ValueError(f'circulaire verwijzing: {" -> ".join(stack + (block_id,))}')
            source_schemas = schemas | imported_schemas
            if block_id not in source_schemas: raise KeyError(block_id)
            return resolve_local_refs(deepcopy(source_schemas[block_id]), stack + (block_id,))
        return {k: resolve_local_refs(v, stack) for k, v in node.items()}
    if isinstance(node, list): return [resolve_local_refs(v, stack) for v in node]
    return node

def validate_instance(instance, block_id, source):
    try: resolved = resolve_local_refs(deepcopy(schemas[block_id]), (block_id,))
    except Exception as e: errors.append(f'{source}: ref-resolutie mislukt: {e}'); return
    for error in Draft202012Validator(resolved, format_checker=FormatChecker()).iter_errors(instance):
        errors.append(f'{source}: {error.json_path}: {error.message}')

for ex in root.glob('_sources/**/example.json'):
    if ex.parent.name == 'tests': continue
    try: instance = json.loads(ex.read_text(encoding='utf-8'))
    except Exception as e: errors.append(f'{ex}: ongeldige JSON: {e}'); continue
    rel = ex.parent.relative_to(root / '_sources')
    validate_instance(instance, prefix + '.'.join(rel.parts), ex)
for ex in root.glob('_sources/**/tests/example.json'):
    try: instance = json.loads(ex.read_text(encoding='utf-8'))
    except Exception as e: errors.append(f'{ex}: ongeldige JSON: {e}'); continue
    rel = ex.parent.parent.relative_to(root / '_sources')
    validate_instance(instance, prefix + '.'.join(rel.parts), ex)
for ex in root.glob('_sources/**/examples.yaml'):
    try: data = yaml.safe_load(ex.read_text(encoding='utf-8'))
    except Exception as e: errors.append(f'{ex}: ongeldige YAML: {e}'); continue
    if not data.get('examples'): errors.append(f'{ex}: geen examples')

# Validate transform declarations, execute Python transforms and validate their results.
transform_count = 0
transform_outputs = {}
for tf in root.glob('_sources/*/*/transforms.yaml'):
    data = yaml.safe_load(tf.read_text(encoding='utf-8'))
    transforms = data.get('transforms') or []
    if not transforms: errors.append(f'{tf}: ten minste één transformatie verwacht'); continue
    example_path = tf.parent / 'example.json'
    for t in transforms:
        transform_count += 1
        if not re.fullmatch(r'[A-Za-z0-9-]+', t.get('id','')): errors.append(f'{tf}: ongeldig transform-id')
        if t.get('type') != 'python': errors.append(f'{tf}: alleen python verwacht')
        try:
            input_data = example_path.read_text(encoding='utf-8')
            env = {'input_data': input_data, 'transform_metadata': SimpleNamespace(source_mime_type='application/json', target_mime_type='application/json', metadata={}, context=SimpleNamespace())}
            exec(t['code'], env)
            output = json.loads(env['output_data'])
            indicator_id = output['indicator']
            rel = tf.parent.relative_to(root / '_sources')
            block_id = prefix + '.'.join(rel.parts)
            validation_id = prefix + 'core.classified-observation-set' if rel.parts[0] == 'classification' else indicator_id
            validate_instance(output, validation_id, tf)
            transform_outputs[(block_id, t['id'])] = output
            src = json.loads(input_data)
            if t['id'] == 'observations-to-score':
                expected = round(max(0, min(10, sum(o['count']*o['partialScore'] for o in src['observations']) / sum(o['count'] for o in src['observations']))), 2)
                if output['score'] != expected: errors.append(f'{tf}: score {output["score"]} != {expected}')
            required_fields = ['observationId','class','classificationRule','partialScore','count']
            if rel.parts[0] == 'classification' or (rel.parts[0] == 'transform' and rel.parts[1] in ('luchtkwaliteit-no2','luchtkwaliteit-pm10')):
                required_fields += ['staObservationId','phenomenonTime','resultTime','datastreamId','datastreamLink','featureOfInterestLink']
            for required in required_fields:
                if any(required not in o for o in output.get('observations',[])): errors.append(f'{tf}: uitvoer mist {required}')
        except Exception as e:
            errors.append(f'{tf} ({t.get("id")}): uitvoering mislukt: {type(e).__name__}: {e}')

# Prefix hygiene.
for p in root.rglob('*'):
    if p.is_file() and p.name != 'validate.py' and p.suffix.lower() in {'.json','.yaml','.yml','.md','.csv','.py','.txt'}:
        deprecated_prefix = '.'.join(('nl','provincie-utrecht','ggo'))
        if deprecated_prefix in p.read_text(encoding='utf-8'):
            errors.append(f'{p}: oude registerprefix aangetroffen')

if len(list(root.glob('_sources/transform/*/transforms.yaml'))) != 16: errors.append('16 aggregatieblokken verwacht')
if len(list(root.glob('_sources/classification/*/transforms.yaml'))) != 2: errors.append('2 classificatieblokken verwacht')
if len(list(root.glob('_sources/core/*/bblock.json'))) != 6: errors.append('6 kernblokken verwacht')
if len(blocks) != 53: errors.append(f'53 building blocks verwacht, gevonden: {len(blocks)}')
if transform_count != 19: errors.append(f'19 uitvoerbare transformaties verwacht, gevonden: {transform_count}')

for slug in ('luchtkwaliteit-no2','luchtkwaliteit-pm10'):
    cid = prefix + 'classification.' + slug
    classified = transform_outputs.get((cid, 'sta-observations-to-partial-scores'))
    if not classified:
        errors.append(f'{cid}: geen classificatie-uitvoer beschikbaar'); continue
    af = root / '_sources' / 'transform' / slug / 'transforms.yaml'
    agg = next(x for x in yaml.safe_load(af.read_text(encoding='utf-8'))['transforms'] if x['id'] == 'observations-to-score')
    try:
        env = {'input_data': json.dumps(classified, ensure_ascii=False), 'transform_metadata': SimpleNamespace(source_mime_type='application/json', target_mime_type='application/json', metadata={}, context=SimpleNamespace())}
        exec(agg['code'], env)
        result = json.loads(env['output_data'])
        validate_instance(result, result['indicator'], af)
        expected = round(max(0, min(10, sum(o['count']*o['partialScore'] for o in classified['observations']) / sum(o['count'] for o in classified['observations']))), 2)
        if result['score'] != expected: errors.append(f'{slug}: ketenscore {result["score"]} != {expected}')
    except Exception as e: errors.append(f'{slug}: volledige keten mislukt: {type(e).__name__}: {e}')
# Validate end-to-end JSON-FG demo contract: score output remains properties-compatible.
for slug in ('luchtkwaliteit-no2','luchtkwaliteit-pm10'):
    jf = root/'demo/air-quality-sensorthings-chain'/(slug+'-04-jsonfg-feature.json')
    try:
        feat=json.loads(jf.read_text(encoding='utf-8'))
        if feat.get('type')!='Feature' or feat.get('properties',{}).get('indicator') != prefix+'score.'+slug:
            errors.append(f'{jf}: ongeldige JSON-FG/GGO-koppeling')
        validate_instance(feat['properties'], prefix+'score.'+slug, jf)
    except Exception as e: errors.append(f'{jf}: JSON-FG-compatibiliteitscontrole mislukt: {e}')
if errors:
    print('\n'.join(errors)); sys.exit(1)
print(f'OK: {len(blocks)} building blocks, {transform_count} uitvoerbare transformaties; SensorThings-import/profiel, voorbeelden, volledige classificatieketens en JSON-FG-uitvoer gecontroleerd.')
