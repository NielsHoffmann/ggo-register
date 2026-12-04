
# GGO-set van geclassificeerde observaties (Schema)

`geonovum-labs.ggo.core.classified-observation-set` *v0.4*

Invoer voor een GGO-scoretransformatie: observaties met klasse, toegepaste classificatieregel, deelscore en gewicht/aantal.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# GGO-set van geclassificeerde SensorThings Observations

Elke rij bewaart de identificatie, self-link, tijd, Datastream en FeatureOfInterest-link van de bron-Observation naast de GGO-klasse, classificatieregel en `partialScore`. `observationId` blijft als stringalias aanwezig voor compatibiliteit met het JSON-FG-scoremodel.

## Examples

### Geclassificeerde voorbeeldobservatie
Fictief voorbeeld dat de expliciete herkomst van een deelscore toont.
#### json
```json
{
  "indicator": "geonovum-labs.ggo.score.luchtkwaliteit-no2",
  "theme": "lucht",
  "healthFunction": "bescherming",
  "projectAreaId": "urn:example:ggo:plangebied:no2-001",
  "areaType": "buiten-centrum",
  "scenario": "feature-demo",
  "observedAt": "2026-12-04T10:30:00Z",
  "calculatedAt": "2026-12-04T11:00:00Z",
  "classificationSource": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html",
  "aggregationMethod": "weighted-mean-by-count",
  "observations": [
    {
      "observationId": "no2-observation-1",
      "staObservationId": "no2-observation-1",
      "staSelfLink": "https://example.org/v1.1/Observations(%27no2-observation-1%27)",
      "phenomenonTime": "2026-12-04T10:30:00Z",
      "resultTime": "2026-12-04T10:35:00Z",
      "datastreamId": "no2-jaargemiddelde",
      "datastreamLink": "https://example.org/v1.1/Observations('no2-observation-1')/Datastream",
      "featureOfInterestLink": "https://example.org/v1.1/Observations('no2-observation-1')/FeatureOfInterest",
      "metric": "jaargemiddelde NO₂",
      "value": 18.5,
      "unit": "µg/m³",
      "unitDefinition": "https://qudt.org/vocab/unit/MicroGM-PER-M3",
      "class": "10-20",
      "count": 1,
      "classificationRule": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#luchtkwaliteit-no2-10-20",
      "partialScore": 8
    }
  ],
  "sourceData": [
    {
      "title": "Synthetische SensorThings Observation voor de GGO-featuredemo",
      "version": "0.4",
      "retrievedAt": "2026-12-04T11:00:00Z"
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
  "projectAreaId": "urn:example:ggo:plangebied:no2-001",
  "areaType": "buiten-centrum",
  "scenario": "feature-demo",
  "observedAt": "2026-12-04T10:30:00Z",
  "calculatedAt": "2026-12-04T11:00:00Z",
  "classificationSource": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html",
  "aggregationMethod": "weighted-mean-by-count",
  "observations": [
    {
      "observationId": "no2-observation-1",
      "staObservationId": "no2-observation-1",
      "staSelfLink": "https://example.org/v1.1/Observations(%27no2-observation-1%27)",
      "phenomenonTime": "2026-12-04T10:30:00Z",
      "resultTime": "2026-12-04T10:35:00Z",
      "datastreamId": "no2-jaargemiddelde",
      "datastreamLink": "https://example.org/v1.1/Observations('no2-observation-1')/Datastream",
      "featureOfInterestLink": "https://example.org/v1.1/Observations('no2-observation-1')/FeatureOfInterest",
      "metric": "jaargemiddelde NO\u2082",
      "value": 18.5,
      "unit": "\u00b5g/m\u00b3",
      "unitDefinition": "https://qudt.org/vocab/unit/MicroGM-PER-M3",
      "class": "10-20",
      "count": 1,
      "classificationRule": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#luchtkwaliteit-no2-10-20",
      "partialScore": 8
    }
  ],
  "sourceData": [
    {
      "title": "Synthetische SensorThings Observation voor de GGO-featuredemo",
      "version": "0.4",
      "retrievedAt": "2026-12-04T11:00:00Z"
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

<file:///github/workspace/no2-observation-1> ns1:unit <https://qudt.org/vocab/unit/MicroGM-PER-M3>,
        "µg/m³" ;
    prov:wasDerivedFrom "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#luchtkwaliteit-no2-10-20" ;
    sosa:hasFeatureOfInterest <https://example.org/v1.1/Observations('no2-observation-1')/FeatureOfInterest> ;
    sosa:hasSimpleResult 1.85e+01 ;
    sosa:observedProperty "jaargemiddelde NO₂" ;
    sosa:phenomenonTime "2026-12-04T10:30:00Z" ;
    sosa:resultTime "2026-12-04T10:35:00Z" ;
    ns2:count 1 ;
    ns2:datastreamId "no2-jaargemiddelde" ;
    ns2:datastreamLink <https://example.org/v1.1/Observations('no2-observation-1')/Datastream> ;
    ns2:observationClass "10-20" ;
    ns2:partialScore 8 ;
    ns2:staObservationId "no2-observation-1" ;
    ns2:staSelfLink <https://example.org/v1.1/Observations(%27no2-observation-1%27)> .

[] prov:hadPrimarySource [ ],
        "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html" ;
    sosa:hasMember <file:///github/workspace/no2-observation-1> ;
    sosa:resultTime "2026-12-04T10:30:00Z" ;
    ns2:aggregationMethod "weighted-mean-by-count" ;
    ns2:areaType "buiten-centrum" ;
    ns2:calculatedAt "2026-12-04T11:00:00Z" ;
    ns2:healthFunction "bescherming" ;
    ns2:indicator "geonovum-labs.ggo.score.luchtkwaliteit-no2" ;
    ns2:projectAreaId "urn:example:ggo:plangebied:no2-001" ;
    ns2:scenario "feature-demo" ;
    ns2:theme "lucht" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: GGO-set van geclassificeerde observaties
description: Expliciete koppeling tussen SensorThings Observations, GGO-classificatieregels
  en deelscores.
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
    minLength: 1
    description: Afgeleid uit phenomenonTime van de eerste Observation; kan een SensorThings
      TimeInstant of TimePeriod zijn.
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
        staObservationId:
          oneOf:
          - type: string
          - type: integer
          x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#staObservationId
        staSelfLink:
          type: string
          format: uri
          x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#staSelfLink
          x-jsonld-type: '@id'
        phenomenonTime:
          type: string
          minLength: 1
          x-jsonld-id: http://www.w3.org/ns/sosa/phenomenonTime
        resultTime:
          type: string
          format: date-time
          x-jsonld-id: http://www.w3.org/ns/sosa/resultTime
        datastreamId:
          oneOf:
          - type: string
          - type: integer
          x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#datastreamId
        datastreamLink:
          type: string
          minLength: 1
          x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#datastreamLink
          x-jsonld-type: '@id'
        featureOfInterestLink:
          type: string
          minLength: 1
          x-jsonld-id: http://www.w3.org/ns/sosa/hasFeatureOfInterest
          x-jsonld-type: '@id'
        unitDefinition:
          type: string
          format: uri
          x-jsonld-id: http://qudt.org/schema/qudt/unit
          x-jsonld-type: '@id'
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
  version: '0.4'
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
        "partialScore": "https://data.provincie-utrecht.nl/def/ggo#partialScore",
        "staObservationId": "https://data.provincie-utrecht.nl/def/ggo#staObservationId",
        "staSelfLink": {
          "@id": "https://data.provincie-utrecht.nl/def/ggo#staSelfLink",
          "@type": "@id"
        },
        "phenomenonTime": "http://www.w3.org/ns/sosa/phenomenonTime",
        "resultTime": "http://www.w3.org/ns/sosa/resultTime",
        "datastreamId": "https://data.provincie-utrecht.nl/def/ggo#datastreamId",
        "datastreamLink": {
          "@id": "https://data.provincie-utrecht.nl/def/ggo#datastreamLink",
          "@type": "@id"
        },
        "featureOfInterestLink": {
          "@id": "http://www.w3.org/ns/sosa/hasFeatureOfInterest",
          "@type": "@id"
        },
        "unitDefinition": {
          "@id": "http://qudt.org/schema/qudt/unit",
          "@type": "@id"
        }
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

