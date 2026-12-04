
# Bewegen – beweegvriendelijkheid (Schema)

`geonovum-labs.ggo.score.bewegen-beweegvriendelijkheid` *v0.2*

GGO-score voor beweegvriendelijkheid.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# Bewegen – beweegvriendelijkheid

**Type:** score-indicator  
**Thema:** bewegen  
**Functie:** bevordering

Drukt uit in hoeverre de ruimtelijke inrichting uitnodigt tot bewegen.

Dit blok profileert `geonovum-labs.ggo.core.score-result` en fixeert `indicator`, `resultType`, `theme` en `healthFunction`. De Utrechtse kwaliteitsniveaus 6, 8 en 10 zijn richtinggevend; indicatorspecifieke drempels en rekenformules moeten inhoudelijk worden vastgesteld.

Bronnen: [GGO-methodiek](https://geo.provincie-utrecht.nl/publiek/GGO/1.%20Beschrijving%20systeem%20en%20inzet%20op%20hoofdlijnen.html) en [technische beschrijving](https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html).

## Examples

### Fictief resultaat: Bewegen – beweegvriendelijkheid
Fictief voorbeeld voor validatie en documentatie; vervang waarden en methode door projectspecifieke GGO-resultaten.
#### json
```json
{
  "indicator": "geonovum-labs.ggo.score.bewegen-beweegvriendelijkheid",
  "resultType": "score",
  "theme": "bewegen",
  "healthFunction": "bevordering",
  "projectAreaId": "voorbeeld-plangebied",
  "areaType": "buiten-centrum",
  "scenario": "voorbeeldvariant",
  "score": 8,
  "qualityLevel": "basis",
  "calculatedAt": "2026-12-02T14:17:08Z",
  "method": "Fictief voorbeeld voor Bewegen – beweegvriendelijkheid; vervang door de vastgestelde GGO-rekenformule."
}

```

#### jsonld
```jsonld
{
  "@context": "https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/score/bewegen-beweegvriendelijkheid/context.jsonld",
  "indicator": "geonovum-labs.ggo.score.bewegen-beweegvriendelijkheid",
  "resultType": "score",
  "theme": "bewegen",
  "healthFunction": "bevordering",
  "projectAreaId": "voorbeeld-plangebied",
  "areaType": "buiten-centrum",
  "scenario": "voorbeeldvariant",
  "score": 8,
  "qualityLevel": "basis",
  "calculatedAt": "2026-12-02T14:17:08Z",
  "method": "Fictief voorbeeld voor Bewegen \u2013 beweegvriendelijkheid; vervang door de vastgestelde GGO-rekenformule."
}
```

#### ttl
```ttl
@prefix ns1: <https://data.provincie-utrecht.nl/def/ggo#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

[] ns1:areaType "buiten-centrum" ;
    ns1:calculatedAt "2026-12-02T14:17:08Z" ;
    ns1:healthFunction "bevordering" ;
    ns1:indicator "geonovum-labs.ggo.score.bewegen-beweegvriendelijkheid" ;
    ns1:method "Fictief voorbeeld voor Bewegen – beweegvriendelijkheid; vervang door de vastgestelde GGO-rekenformule." ;
    ns1:projectAreaId "voorbeeld-plangebied" ;
    ns1:qualityLevel "basis" ;
    ns1:resultType "score" ;
    ns1:scenario "voorbeeldvariant" ;
    ns1:score 8 ;
    ns1:theme "bewegen" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: "Bewegen \u2013 beweegvriendelijkheid"
description: Drukt uit in hoeverre de ruimtelijke inrichting uitnodigt tot bewegen.
allOf:
- $ref: https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/score-result/schema.yaml
- type: object
  properties:
    indicator:
      const: geonovum-labs.ggo.score.bewegen-beweegvriendelijkheid
    resultType:
      const: score
    theme:
      const: bewegen
    healthFunction:
      const: bevordering
x-bblocks-metadata:
  itemIdentifier: geonovum-labs.ggo.score.bewegen-beweegvriendelijkheid
  register: https://nielshoffmann.github.io/ggo-register/build/register.json
  version: '0.2'
  dateOfLastChange: '2026-12-04'

```

Links to the schema:

* YAML version: [schema.yaml](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/score/bewegen-beweegvriendelijkheid/schema.json)
* JSON version: [schema.json](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/score/bewegen-beweegvriendelijkheid/schema.yaml)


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
[context.jsonld](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/score/bewegen-beweegvriendelijkheid/context.jsonld)


# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/NielsHoffmann/ggo-register](https://github.com/NielsHoffmann/ggo-register)
* Path: `_sources/score/bewegen-beweegvriendelijkheid`

