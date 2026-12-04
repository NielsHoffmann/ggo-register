
# GGO-score-resultaat (Schema)

`geonovum-labs.ggo.core.score-result` *v0.4*

Generiek gegevensmodel voor een GGO-kwaliteitsscore van 0 tot en met 10 voor één indicator en één plangebied.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# GGO-score-resultaat

Generiek resultaatmodel voor één GGO-indicator met een score van **0 tot en met 10**. De methodiek onderscheidt minimale kwaliteit (6), basiskwaliteit (8) en optimale kwaliteit (10). Scores worden per indicator vastgesteld; dit blok bevat bewust geen totaalscore.

De eigenschap `observations` bewaart nu de volledige herleidingsketen van iedere bijdrage aan de score: `observationId`, de waargenomen `class`, de toegepaste `classificationRule`, `partialScore` en `count`. De blokken onder `transform/` zetten een `geonovum-labs.ggo.core.classified-observation-set` om in dit resultaatmodel.

Bronnen: [GGO-methodiek](https://geo.provincie-utrecht.nl/publiek/GGO/1.%20Beschrijving%20systeem%20en%20inzet%20op%20hoofdlijnen.html) en [technische beschrijving](https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html).

## Examples

### Fictief GGO-score-resultaat
Fictief voorbeeld voor validatie en documentatie; vervang waarden en methode door projectspecifieke GGO-resultaten.
#### json
```json
{
  "indicator": "geonovum-labs.ggo.score.geluid-wegverkeer",
  "resultType": "score",
  "theme": "geluid",
  "healthFunction": "bescherming",
  "projectAreaId": "voorbeeld-plangebied",
  "areaType": "buiten-centrum",
  "scenario": "voorbeeldvariant",
  "score": 8,
  "qualityLevel": "basis",
  "calculatedAt": "2026-12-02T14:17:08Z",
  "method": "Fictieve voorbeeldberekening; vervang door de vastgestelde GGO-rekenformule."
}

```

#### jsonld
```jsonld
{
  "@context": "https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/score-result/context.jsonld",
  "indicator": "geonovum-labs.ggo.score.geluid-wegverkeer",
  "resultType": "score",
  "theme": "geluid",
  "healthFunction": "bescherming",
  "projectAreaId": "voorbeeld-plangebied",
  "areaType": "buiten-centrum",
  "scenario": "voorbeeldvariant",
  "score": 8,
  "qualityLevel": "basis",
  "calculatedAt": "2026-12-02T14:17:08Z",
  "method": "Fictieve voorbeeldberekening; vervang door de vastgestelde GGO-rekenformule."
}
```

#### ttl
```ttl
@prefix ns1: <https://data.provincie-utrecht.nl/def/ggo#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

[] ns1:areaType "buiten-centrum" ;
    ns1:calculatedAt "2026-12-02T14:17:08Z" ;
    ns1:healthFunction "bescherming" ;
    ns1:indicator "geonovum-labs.ggo.score.geluid-wegverkeer" ;
    ns1:method "Fictieve voorbeeldberekening; vervang door de vastgestelde GGO-rekenformule." ;
    ns1:projectAreaId "voorbeeld-plangebied" ;
    ns1:qualityLevel "basis" ;
    ns1:resultType "score" ;
    ns1:scenario "voorbeeldvariant" ;
    ns1:score 8 ;
    ns1:theme "geluid" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: GGO-score-resultaat
description: "Resultaat van \xE9\xE9n GGO-score-indicator voor \xE9\xE9n plangebied.
  Scores worden per indicator bepaald; er is geen totaalscore over indicatoren."
type: object
additionalProperties: false
required:
- indicator
- resultType
- theme
- healthFunction
- projectAreaId
- areaType
- score
- qualityLevel
- calculatedAt
- method
properties:
  indicator:
    type: string
    minLength: 1
    description: Volledige identifier van het indicatorspecifieke OGC Block.
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#indicator
  resultType:
    const: score
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#resultType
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
    description: Bijvoorbeeld uitgangssituatie, planvariant A of voorkeursalternatief.
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#scenario
  score:
    type: number
    minimum: 0
    maximum: 10
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#score
  qualityLevel:
    enum:
    - onder-minimum
    - minimum
    - tussen-minimum-en-basis
    - basis
    - tussen-basis-en-optimum
    - optimum
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#qualityLevel
  calculatedAt:
    type: string
    format: date-time
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#calculatedAt
  method:
    type: string
    minLength: 1
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#method
  observations:
    type: array
    items:
      type: object
      additionalProperties: false
      required:
      - metric
      properties:
        metric:
          type: string
        value:
          oneOf:
          - type: number
          - type: integer
          - type: string
          - type: boolean
        unit:
          type: string
        class:
          type: string
        count:
          type: integer
          minimum: 0
        percentage:
          type: number
          minimum: 0
          maximum: 100
        observationId:
          type: string
          minLength: 1
          description: Stabiele identificatie van de bronobservatie binnen de berekening.
          x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#observationId
        classificationRule:
          type: string
          minLength: 1
          description: Identificatie of verwijzing van de toegepaste rij/regel uit
            de classificatietabel.
          x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#classificationRule
        partialScore:
          type: number
          minimum: 0
          maximum: 11
          description: De scoreklasse die de classificatieregel aan deze observatie
            toekent; 11 is toegestaan als interne bovengrens en wordt in het eindresultaat
            begrensd op 10.
          x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#partialScore
        staObservationId:
          oneOf:
          - type: string
          - type: integer
          description: Exacte @iot.id van de SensorThings Observation.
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
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#observations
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
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#sourceData
  remarks:
    type: string
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#remarks
x-bblocks-metadata:
  itemIdentifier: geonovum-labs.ggo.core.score-result
  register: https://nielshoffmann.github.io/ggo-register/build/register.json
  version: '0.4'
  dateOfLastChange: '2026-12-04'

```

Links to the schema:

* YAML version: [schema.yaml](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/score-result/schema.json)
* JSON version: [schema.json](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/score-result/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "indicator": "https://data.provincie-utrecht.nl/def/ggo#indicator",
    "resultType": "https://data.provincie-utrecht.nl/def/ggo#resultType",
    "theme": "https://data.provincie-utrecht.nl/def/ggo#theme",
    "healthFunction": "https://data.provincie-utrecht.nl/def/ggo#healthFunction",
    "projectAreaId": "https://data.provincie-utrecht.nl/def/ggo#projectAreaId",
    "areaType": "https://data.provincie-utrecht.nl/def/ggo#areaType",
    "scenario": "https://data.provincie-utrecht.nl/def/ggo#scenario",
    "score": "https://data.provincie-utrecht.nl/def/ggo#score",
    "qualityLevel": "https://data.provincie-utrecht.nl/def/ggo#qualityLevel",
    "calculatedAt": "https://data.provincie-utrecht.nl/def/ggo#calculatedAt",
    "method": "https://data.provincie-utrecht.nl/def/ggo#method",
    "observations": {
      "@context": {
        "observationId": "https://data.provincie-utrecht.nl/def/ggo#observationId",
        "classificationRule": "https://data.provincie-utrecht.nl/def/ggo#classificationRule",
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
      "@id": "https://data.provincie-utrecht.nl/def/ggo#observations"
    },
    "sourceData": "https://data.provincie-utrecht.nl/def/ggo#sourceData",
    "remarks": "https://data.provincie-utrecht.nl/def/ggo#remarks",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/score-result/context.jsonld)


# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/NielsHoffmann/ggo-register](https://github.com/NielsHoffmann/ggo-register)
* Path: `_sources/core/score-result`

