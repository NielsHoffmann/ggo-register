
# GGO-set van ruwe observaties (Schema)

`geonovum-labs.ggo.core.raw-observation-set` *v0.3*

Invoer voor een GGO-classificatietransformatie: numerieke observaties met eenheid en optioneel identificatie, meetgrootheid en gewicht/aantal.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# GGO-set van ruwe observaties

Dit kernblok beschrijft de invoer vóór classificatie. Per observatie zijn alleen `value` en `unit` verplicht. De indicatorspecifieke classificatieblokken vullen een ontbrekende `observationId`, `metric` en `count` deterministisch aan en voegen `class`, `classificationRule` en `partialScore` toe.

De uitvoer voldoet aan `geonovum-labs.ggo.core.classified-observation-set` en kan rechtstreeks naar het aggregatieblok voor dezelfde indicator.

## Examples

### Ruwe NO₂-observatie
Minimale invoer met de waarde uit de featuredemo.
#### json
```json
{
  "indicator": "geonovum-labs.ggo.score.luchtkwaliteit-no2",
  "theme": "lucht",
  "healthFunction": "bescherming",
  "projectAreaId": "voorbeeld-plangebied",
  "areaType": "buiten-centrum",
  "scenario": "feature-demo",
  "observedAt": "2026-12-04T10:30:00Z",
  "calculatedAt": "2026-12-04T11:00:00Z",
  "observations": [
    {
      "value": 18.5,
      "unit": "µg/m³"
    }
  ],
  "sourceData": [
    {
      "title": "Synthetische observatie voor de GGO-featuredemo",
      "version": "0.3",
      "retrievedAt": "2026-12-04T11:00:00Z"
    }
  ],
  "remarks": "De classificatietransformatie vult observationId, metric, count, class, classificationRule en partialScore aan."
}

```

#### jsonld
```jsonld
{
  "@context": "https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/raw-observation-set/context.jsonld",
  "indicator": "geonovum-labs.ggo.score.luchtkwaliteit-no2",
  "theme": "lucht",
  "healthFunction": "bescherming",
  "projectAreaId": "voorbeeld-plangebied",
  "areaType": "buiten-centrum",
  "scenario": "feature-demo",
  "observedAt": "2026-12-04T10:30:00Z",
  "calculatedAt": "2026-12-04T11:00:00Z",
  "observations": [
    {
      "value": 18.5,
      "unit": "\u00b5g/m\u00b3"
    }
  ],
  "sourceData": [
    {
      "title": "Synthetische observatie voor de GGO-featuredemo",
      "version": "0.3",
      "retrievedAt": "2026-12-04T11:00:00Z"
    }
  ],
  "remarks": "De classificatietransformatie vult observationId, metric, count, class, classificationRule en partialScore aan."
}
```

#### ttl
```ttl
@prefix ns1: <http://qudt.org/schema/qudt/> .
@prefix ns2: <https://data.provincie-utrecht.nl/def/ggo#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix sosa: <http://www.w3.org/ns/sosa/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

[] prov:hadPrimarySource [ ] ;
    sosa:hasMember [ ns1:unit "µg/m³" ;
            sosa:hasSimpleResult 1.85e+01 ] ;
    sosa:resultTime "2026-12-04T10:30:00Z" ;
    ns2:areaType "buiten-centrum" ;
    ns2:calculatedAt "2026-12-04T11:00:00Z" ;
    ns2:healthFunction "bescherming" ;
    ns2:indicator "geonovum-labs.ggo.score.luchtkwaliteit-no2" ;
    ns2:projectAreaId "voorbeeld-plangebied" ;
    ns2:scenario "feature-demo" ;
    ns2:theme "lucht" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: GGO-set van ruwe observaties
description: Ruwe numerieke observaties die nog naar een klasse en deelscore moeten
  worden getransformeerd.
type: object
additionalProperties: false
required:
- indicator
- projectAreaId
- areaType
- observedAt
- calculatedAt
- observations
properties:
  indicator:
    type: string
    minLength: 1
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#indicator
  theme:
    type: string
    default: lucht
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#theme
  healthFunction:
    enum:
    - bescherming
    - bevordering
    default: bescherming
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
  observations:
    type: array
    minItems: 1
    items:
      type: object
      additionalProperties: false
      required:
      - value
      - unit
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
          type: number
          minimum: 0
          x-jsonld-id: http://www.w3.org/ns/sosa/hasSimpleResult
        unit:
          type: string
          minLength: 1
          x-jsonld-id: http://qudt.org/schema/qudt/unit
        count:
          type: integer
          minimum: 0
          default: 1
          x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#count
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
  itemIdentifier: geonovum-labs.ggo.core.raw-observation-set
  register: https://nielshoffmann.github.io/ggo-register/build/register.json
  version: '0.3'
  dateOfLastChange: '2026-12-04'

```

Links to the schema:

* YAML version: [schema.yaml](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/raw-observation-set/schema.json)
* JSON version: [schema.json](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/raw-observation-set/schema.yaml)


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
    "observations": {
      "@context": {
        "observationId": "@id",
        "metric": "http://www.w3.org/ns/sosa/observedProperty",
        "value": "http://www.w3.org/ns/sosa/hasSimpleResult",
        "unit": "http://qudt.org/schema/qudt/unit",
        "count": "https://data.provincie-utrecht.nl/def/ggo#count"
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
[context.jsonld](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/raw-observation-set/context.jsonld)


# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/NielsHoffmann/ggo-register](https://github.com/NielsHoffmann/ggo-register)
* Path: `_sources/core/raw-observation-set`

