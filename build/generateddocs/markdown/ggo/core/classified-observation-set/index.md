
# GGO-set van geclassificeerde observaties (Schema)

`geonovum-labs.ggo.core.classified-observation-set` *v0.2*

Invoer voor een GGO-scoretransformatie: observaties met klasse, toegepaste classificatieregel, deelscore en gewicht/aantal.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# GGO-set van geclassificeerde observaties

Dit blok maakt de ontbrekende tussenlaag expliciet tussen een gemeten of getelde observatie en een GGO-score.
Iedere invoerobservatie bevat:

- `observationId`: herleidbare bronobservatie;
- `class`: de klasse uit de indicatorspecifieke tabel;
- `classificationRule`: de rij of regel die de classificatie motiveert;
- `partialScore`: de scoreklasse die de tabel aan die observatie toekent;
- `count`: het aantal objecten waarop de observatie betrekking heeft.

De bijbehorende transformatieblokken berekenen de indicatorscore als gewogen gemiddelde van de deelscores en bewaren deze gegevens in het score-resultaat. De bron voor de classificatie is de [technische beschrijving](https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html).

## Examples

### Geclassificeerde voorbeeldobservatie
Fictief voorbeeld dat de expliciete herkomst van een deelscore toont.
#### json
```json
{
  "indicator": "geonovum-labs.ggo.score.luchtkwaliteit-no2",
  "theme": "lucht",
  "healthFunction": "bescherming",
  "projectAreaId": "voorbeeld-plangebied",
  "areaType": "buiten-centrum",
  "scenario": "voorbeeldvariant",
  "observedAt": "2026-12-04T10:30:00Z",
  "calculatedAt": "2026-12-04T11:00:00Z",
  "classificationSource": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html",
  "aggregationMethod": "weighted-mean-by-count",
  "observations": [
    {
      "observationId": "obs-1",
      "metric": "NO2",
      "value": 18.0,
      "unit": "µg/m³",
      "class": "voorbeeldklasse",
      "count": 1,
      "classificationRule": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#voorbeeldregel",
      "partialScore": 8
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": "https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/classified-observation-set/context.jsonld",
  "indicator": "geonovum-labs.ggo.score.luchtkwaliteit-no2",
  "theme": "lucht",
  "healthFunction": "bescherming",
  "projectAreaId": "voorbeeld-plangebied",
  "areaType": "buiten-centrum",
  "scenario": "voorbeeldvariant",
  "observedAt": "2026-12-04T10:30:00Z",
  "calculatedAt": "2026-12-04T11:00:00Z",
  "classificationSource": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html",
  "aggregationMethod": "weighted-mean-by-count",
  "observations": [
    {
      "observationId": "obs-1",
      "metric": "NO2",
      "value": 18.0,
      "unit": "\u00b5g/m\u00b3",
      "class": "voorbeeldklasse",
      "count": 1,
      "classificationRule": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#voorbeeldregel",
      "partialScore": 8
    }
  ]
}
```

#### ttl
```ttl
@prefix ns1: <http://qudt.org/schema/qudt/> .
@prefix ns2: <https://data.provincie-utrecht.nl/def/ggo#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix sosa: <http://www.w3.org/ns/sosa/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<file:///github/workspace/obs-1> ns1:unit "µg/m³" ;
    prov:wasDerivedFrom "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#voorbeeldregel" ;
    sosa:hasSimpleResult 1.8e+01 ;
    sosa:observedProperty "NO2" ;
    ns2:count 1 ;
    ns2:observationClass "voorbeeldklasse" ;
    ns2:partialScore 8 .

[] prov:hadPrimarySource "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html" ;
    sosa:hasMember <file:///github/workspace/obs-1> ;
    sosa:resultTime "2026-12-04T10:30:00Z" ;
    ns2:aggregationMethod "weighted-mean-by-count" ;
    ns2:areaType "buiten-centrum" ;
    ns2:calculatedAt "2026-12-04T11:00:00Z" ;
    ns2:healthFunction "bescherming" ;
    ns2:indicator "geonovum-labs.ggo.score.luchtkwaliteit-no2" ;
    ns2:projectAreaId "voorbeeld-plangebied" ;
    ns2:scenario "voorbeeldvariant" ;
    ns2:theme "lucht" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: GGO-set van geclassificeerde observaties
description: Een expliciete en herleidbare koppeling tussen bronobservaties, classificatieregels
  uit een indicatortabel en deelscores.
type: object
additionalProperties: false
required:
- indicator
- theme
- healthFunction
- projectAreaId
- areaType
- observedAt
- calculatedAt
- classificationSource
- aggregationMethod
- observations
properties:
  indicator:
    type: string
    minLength: 1
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#indicator
  theme:
    type: string
    minLength: 1
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#theme
  healthFunction:
    enum:
    - bescherming
    - bevordering
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#healthFunction
  projectAreaId:
    type: string
    minLength: 1
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#projectAreaId
  areaType:
    type: string
    enum:
    - centrum-stedelijk
    - buiten-centrum
    - groenstedelijk
    - centrum-dorps
    - industrie
    - bedrijven
    - kantoren-en-publiek-intensieve-voorzieningen
    - landelijk-gebied-stedelijk-uitloopgebied
    - landelijk-gebied-agrarisch
    - landelijk-gebied-verweving-van-functies
    - landelijk-gebied-hoofdfunctie-natuur
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#areaType
  scenario:
    type: string
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#scenario
  observedAt:
    type: string
    format: date-time
    x-jsonld-id: http://www.w3.org/ns/sosa/resultTime
  calculatedAt:
    type: string
    format: date-time
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#calculatedAt
  classificationSource:
    type: string
    format: uri
    description: Bron van de indicatorspecifieke classificatietabel.
    x-jsonld-id: http://www.w3.org/ns/prov#hadPrimarySource
  aggregationMethod:
    const: weighted-mean-by-count
    description: "Eindscore = som(aantal \xD7 deelscore) / som(aantal), daarna begrensd
      op 0\u201310."
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#aggregationMethod
  observations:
    type: array
    minItems: 1
    items:
      type: object
      additionalProperties: false
      required:
      - observationId
      - metric
      - class
      - count
      - classificationRule
      - partialScore
      properties:
        observationId:
          type: string
          minLength: 1
          x-jsonld-id: '@id'
        metric:
          type: string
          minLength: 1
          x-jsonld-id: http://www.w3.org/ns/sosa/observedProperty
        value:
          oneOf:
          - type: number
          - type: string
          x-jsonld-id: http://www.w3.org/ns/sosa/hasSimpleResult
        unit:
          type: string
          x-jsonld-id: http://qudt.org/schema/qudt/unit
        class:
          type: string
          minLength: 1
          x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#observationClass
        count:
          type: integer
          minimum: 0
          x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#count
        classificationRule:
          type: string
          minLength: 1
          x-jsonld-id: http://www.w3.org/ns/prov#wasDerivedFrom
        partialScore:
          type: number
          minimum: 0
          maximum: 11
          x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#partialScore
    x-jsonld-id: http://www.w3.org/ns/sosa/hasMember
    x-jsonld-container: '@set'
  sourceData:
    type: array
    items:
      type: object
      additionalProperties: false
      required:
      - title
      properties:
        title:
          type: string
        uri:
          type: string
          format: uri
        version:
          type: string
        retrievedAt:
          type: string
          format: date-time
    x-jsonld-id: http://www.w3.org/ns/prov#hadPrimarySource
  remarks:
    type: string
x-bblocks-metadata:
  itemIdentifier: geonovum-labs.ggo.core.classified-observation-set
  register: https://nielshoffmann.github.io/ggo-register/build/register.json
  version: '0.2'
  dateOfLastChange: '2026-12-04'

```

Links to the schema:

* YAML version: [schema.yaml](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/classified-observation-set/schema.json)
* JSON version: [schema.json](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/classified-observation-set/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "indicator": "https://data.provincie-utrecht.nl/def/ggo#indicator",
    "theme": "https://data.provincie-utrecht.nl/def/ggo#theme",
    "healthFunction": "https://data.provincie-utrecht.nl/def/ggo#healthFunction",
    "projectAreaId": "https://data.provincie-utrecht.nl/def/ggo#projectAreaId",
    "areaType": "https://data.provincie-utrecht.nl/def/ggo#areaType",
    "scenario": "https://data.provincie-utrecht.nl/def/ggo#scenario",
    "observedAt": "http://www.w3.org/ns/sosa/resultTime",
    "calculatedAt": "https://data.provincie-utrecht.nl/def/ggo#calculatedAt",
    "classificationSource": "http://www.w3.org/ns/prov#hadPrimarySource",
    "aggregationMethod": "https://data.provincie-utrecht.nl/def/ggo#aggregationMethod",
    "observations": {
      "@context": {
        "observationId": "@id",
        "metric": "http://www.w3.org/ns/sosa/observedProperty",
        "value": "http://www.w3.org/ns/sosa/hasSimpleResult",
        "unit": "http://qudt.org/schema/qudt/unit",
        "class": "https://data.provincie-utrecht.nl/def/ggo#observationClass",
        "count": "https://data.provincie-utrecht.nl/def/ggo#count",
        "classificationRule": "http://www.w3.org/ns/prov#wasDerivedFrom",
        "partialScore": "https://data.provincie-utrecht.nl/def/ggo#partialScore"
      },
      "@id": "http://www.w3.org/ns/sosa/hasMember",
      "@container": "@set"
    },
    "sourceData": "http://www.w3.org/ns/prov#hadPrimarySource",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/classified-observation-set/context.jsonld)


# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/NielsHoffmann/ggo-register](https://github.com/NielsHoffmann/ggo-register)
* Path: `_sources/core/classified-observation-set`

