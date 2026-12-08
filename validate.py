from pathlib import Path
import json, yaml, subprocess, sys, math, zipfile
from jsonschema import Draft202012Validator
ROOT=Path(__file__).resolve().parent
errors=[]
for p in ROOT.rglob('*.json'):
    try: json.loads(p.read_text(encoding='utf-8'))
    except Exception as e: errors.append(f'JSON {p}: {e}')
for p in ROOT.rglob('*.yaml'):
    try: yaml.safe_load(p.read_text(encoding='utf-8'))
    except Exception as e: errors.append(f'YAML {p}: {e}')
ids=[]
prefix=yaml.safe_load((ROOT/'bblocks-config.yaml').read_text())['identifier-prefix']
for p in ROOT.glob('_sources/**/bblock.json'):
    rel=p.parent.relative_to(ROOT/'_sources'); ids.append(prefix+'.'.join(rel.parts))
    if not (p.parent/'description.md').exists(): errors.append(f'missing description {p.parent}')
    if not (p.parent/'schema.yaml').exists(): errors.append(f'missing schema {p.parent}')
if len(ids)!=len(set(ids)): errors.append('duplicate identifiers')
# Check all schemas structurally (references need not resolve for check_schema).
for p in ROOT.glob('_sources/**/schema.yaml'):
    try: Draft202012Validator.check_schema(yaml.safe_load(p.read_text()))
    except Exception as e: errors.append(f'schema {p}: {e}')
# Execute end-to-end chain and compare material result.
script=ROOT/'_sources/transform/no2-dwelling-score/transforms/no2_dwellings_to_score.py'
inp=ROOT/'demo/no2-dwelling-chain/01-input-sensorthings-contours-and-dwellings.json'
expected=json.loads((ROOT/'demo/no2-dwelling-chain/02-output-dwelling-weighted-score.json').read_text())
r=subprocess.run([sys.executable,str(script)],input=inp.read_text(),text=True,capture_output=True)
if r.returncode: errors.append('transform failed: '+r.stderr)
else:
    actual=json.loads(r.stdout)
    if actual!=expected: errors.append('transform output differs from fixture')
    if sum(b['dwellingCount'] for b in actual['dwellingExposure']['bands']) != actual['dwellingExposure']['totalDwellings']: errors.append('dwelling counts do not reconcile')
    if abs(sum(b['dwellingShare'] for b in actual['dwellingExposure']['bands'])-1)>1e-9: errors.append('dwelling shares do not sum to 1')
    c=actual['calculation']; recomputed=min(10,max(0,(1/c['weightedExposureFactor'])/c['profileReferenceFactor']*6))
    if abs(recomputed-actual['score'])>1e-5: errors.append('score does not recompute')
    feature=json.loads((ROOT/'demo/no2-dwelling-chain/03-jsonfg-feature.json').read_text())
    if feature.get('properties') != actual: errors.append('JSON-FG properties do not equal transformation output')
# Resolve local bblocks:// references and validate the two principal fixtures.
index={}
for p in ROOT.glob('_sources/**/schema.yaml'):
    ident=prefix+'.'.join(p.parent.relative_to(ROOT/'_sources').parts)
    index[ident]=yaml.safe_load(p.read_text())
def deref(node):
    if isinstance(node,dict):
        if set(node)=={'$ref'} and str(node['$ref']).startswith('bblocks://'):
            ident=node['$ref'][10:]
            if ident in index: return deref(index[ident])
        return {k:deref(v) for k,v in node.items()}
    if isinstance(node,list): return [deref(v) for v in node]
    return node
try:
    Draft202012Validator(deref(index['geonovum-labs.ggo.core.dwelling-exposure-input'])).validate(json.loads(inp.read_text()))
    Draft202012Validator(deref(index['geonovum-labs.ggo.score.luchtkwaliteit-no2'])).validate(expected)
except Exception as e: errors.append('fixture schema validation: '+str(e))
# Negative tests: uncovered and overlapping dwelling must fail.
data=json.loads(inp.read_text())
data['dwellingSet']['dwellings'][0]['geometry']['coordinates']=[99,99]
r=subprocess.run([sys.executable,str(script)],input=json.dumps(data),text=True,capture_output=True)
if r.returncode==0: errors.append('uncovered dwelling negative test unexpectedly passed')
data=json.loads(inp.read_text()); dup=dict(data['contourObservations']['observations'][0]); dup['@iot.id']='overlap'; data['contourObservations']['observations'].append(dup)
r=subprocess.run([sys.executable,str(script)],input=json.dumps(data),text=True,capture_output=True)
if r.returncode==0: errors.append('overlap negative test unexpectedly passed')
if errors:
    print('\n'.join(errors)); sys.exit(1)
print(f'OK: {len(ids)} unique building blocks; JSON/YAML/schema checks passed; end-to-end score {expected["score"]}; 2 negative spatial tests passed.')
