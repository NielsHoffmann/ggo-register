import json, math

BANDS = [
 {"id":"lt-10","label":"< 10 µg/m³","minimum":None,"maximum":10,"minInclusive":False,"maxInclusive":False,"categoryWeight":3.0},
 {"id":"10-12","label":"10 – < 12 µg/m³","minimum":10,"maximum":12,"minInclusive":True,"maxInclusive":False,"categoryWeight":3.0},
 {"id":"12-14","label":"12 – < 14 µg/m³","minimum":12,"maximum":14,"minInclusive":True,"maxInclusive":False,"categoryWeight":3.16},
 {"id":"14-16","label":"14 – < 16 µg/m³","minimum":14,"maximum":16,"minInclusive":True,"maxInclusive":False,"categoryWeight":3.41},
 {"id":"16-18","label":"16 – < 18 µg/m³","minimum":16,"maximum":18,"minInclusive":True,"maxInclusive":False,"categoryWeight":3.75},
 {"id":"18-20","label":"18 – < 20 µg/m³","minimum":18,"maximum":20,"minInclusive":True,"maxInclusive":False,"categoryWeight":4.29},
 {"id":"20-22","label":"20 – < 22 µg/m³","minimum":20,"maximum":22,"minInclusive":True,"maxInclusive":False,"categoryWeight":5.0},
 {"id":"22-24","label":"22 – < 24 µg/m³","minimum":22,"maximum":24,"minInclusive":True,"maxInclusive":False,"categoryWeight":6.0},
 {"id":"24-26","label":"24 – < 26 µg/m³","minimum":24,"maximum":26,"minInclusive":True,"maxInclusive":False,"categoryWeight":7.5},
 {"id":"26-28","label":"26 – < 28 µg/m³","minimum":26,"maximum":28,"minInclusive":True,"maxInclusive":False,"categoryWeight":10.0},
 {"id":"28-32","label":"28 – 32 µg/m³","minimum":28,"maximum":32,"minInclusive":True,"maxInclusive":True,"categoryWeight":15.0},
 {"id":"gt-32","label":"> 32 µg/m³","minimum":32,"maximum":None,"minInclusive":False,"maxInclusive":False,"categoryWeight":30.0}
]

def norm_unit(s):
    return str(s).strip().lower().replace('μ','µ').replace('³','3').replace(' ','')

def classify(v):
    for b in BANDS:
        lo=b['minimum']; hi=b['maximum']
        oklo = lo is None or (v >= lo if b['minInclusive'] else v > lo)
        okhi = hi is None or (v <= hi if b['maxInclusive'] else v < hi)
        if oklo and okhi: return b
    raise ValueError(f'NO2 value {v} does not match a category')

def point_in_ring(x,y,ring):
    inside=False
    j=len(ring)-1
    for i in range(len(ring)):
        xi,yi=ring[i][0],ring[i][1]; xj,yj=ring[j][0],ring[j][1]
        if ((yi>y)!=(yj>y)) and (x < (xj-xi)*(y-yi)/(yj-yi)+xi): inside=not inside
        j=i
    return inside

def point_in_polygon(x,y,coords):
    return bool(coords) and point_in_ring(x,y,coords[0]) and not any(point_in_ring(x,y,h) for h in coords[1:])

def contains(geom,p):
    x,y=p
    if geom['type']=='Polygon': return point_in_polygon(x,y,geom['coordinates'])
    if geom['type']=='MultiPolygon': return any(point_in_polygon(x,y,c) for c in geom['coordinates'])
    raise ValueError('Contour geometry must be Polygon or MultiPolygon')

def quality(score):
    if score >= 10: return 'optimale-kwaliteit'
    if score >= 8: return 'basiskwaliteit'
    if score >= 6: return 'minimale-kwaliteit'
    return 'onder-minimale-kwaliteit'

def transform(data):
    observations=data['contourObservations']['observations']; houses=data['dwellingSet']['dwellings']
    prepared=[]
    for o in observations:
        unit=o['Datastream']['unitOfMeasurement']['symbol']
        if norm_unit(unit) not in {'µg/m3','ug/m3'}: raise ValueError(f'Unsupported NO2 unit: {unit}')
        b=classify(float(o['result']))
        prepared.append((o,b,o['FeatureOfInterest']['feature']))
    counts={b['id']:0 for b in BANDS}; obsids={b['id']:[] for b in BANDS}; unclassified=[]
    for h in houses:
        p=h['geometry']['coordinates']; hits=[(o,b) for o,b,g in prepared if contains(g,p)]
        if len(hits)>1: raise ValueError(f'Dwelling {h["id"]} intersects multiple contours')
        if not hits: unclassified.append(h['id']); continue
        o,b=hits[0]; counts[b['id']]+=1
        if o['@iot.id'] not in obsids[b['id']]: obsids[b['id']].append(o['@iot.id'])
    total=len(houses); classified=total-len(unclassified)
    if total < 1: raise ValueError('At least one dwelling is required')
    if unclassified: raise ValueError(f'{len(unclassified)} dwellings are not covered by a contour')
    bands=[]
    for b in BANDS:
        if counts[b['id']]:
            bands.append({'class':b['id'],'label':b['label'],'minimum':b['minimum'],'maximum':b['maximum'],'categoryWeight':b['categoryWeight'],'dwellingCount':counts[b['id']],'dwellingShare':counts[b['id']]/total,'observationIds':obsids[b['id']]})
    weighted=sum(x['dwellingCount']*x['categoryWeight'] for x in bands)
    factor=weighted/total; partial=1/factor; ref=float(data['profileReferenceFactor'])
    score=max(0,min(10,(partial/ref)*6))
    distribution={'indicator':'luchtkwaliteit-no2','planAreaId':data['planAreaId'],'areaType':data['areaType'],'totalDwellings':total,'classifiedDwellings':classified,'unclassifiedDwellings':0,'coverageComplete':True,'bands':bands,'sourceObservations':[{'@iot.id':o['@iot.id'],'@iot.selfLink':o.get('@iot.selfLink'),'result':o['result'],'unit':o['Datastream']['unitOfMeasurement']['symbol']} for o in observations]}
    return {'indicator':'luchtkwaliteit-no2','areaType':data['areaType'],'score':round(score,6),'qualityLevel':quality(score),'calculation':{'method':'dwelling-count-weighted-contours','totalDwellings':total,'weightedSum':round(weighted,6),'weightedExposureFactor':round(factor,6),'inversePartialScore':round(partial,6),'profileReferenceFactor':ref,'parameterStatus':data['parameterStatus'],'formula':'clamp((1 / (Σ(woningen × categorieweging) / totaal_woningen)) / profielreferentiefactor × 6, 0, 10)','bands':bands},'dwellingExposure':distribution,'sourceObservations':distribution['sourceObservations']}

if 'input_data' in globals():
    output_data=json.dumps(transform(json.loads(input_data)),ensure_ascii=False,indent=2)
elif __name__=='__main__':
    import sys
    print(json.dumps(transform(json.load(sys.stdin)),ensure_ascii=False,indent=2))
