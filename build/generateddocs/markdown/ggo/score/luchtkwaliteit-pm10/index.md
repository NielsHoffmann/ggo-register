
# Luchtkwaliteit – PM10 (Schema)

`geonovum-labs.ggo.score.luchtkwaliteit-pm10` *v0.2*

GGO-score voor fijnstof PM10.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# Luchtkwaliteit – PM10

**Type:** score-indicator  
**Thema:** lucht  
**Functie:** bescherming

Drukt de luchtkwaliteit uit aan de hand van PM10-concentratieklassen en de daaraan blootgestelde woningen of populatie.

Dit blok profileert `geonovum-labs.ggo.core.score-result` en fixeert `indicator`, `resultType`, `theme` en `healthFunction`. De Utrechtse kwaliteitsniveaus 6, 8 en 10 zijn richtinggevend; indicatorspecifieke drempels en rekenformules moeten inhoudelijk worden vastgesteld.

Bronnen: [GGO-methodiek](https://geo.provincie-utrecht.nl/publiek/GGO/1.%20Beschrijving%20systeem%20en%20inzet%20op%20hoofdlijnen.html) en [technische beschrijving](https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html).

## Examples

### Fictief resultaat: Luchtkwaliteit – PM10
Fictief voorbeeld voor validatie en documentatie; vervang waarden en methode door projectspecifieke GGO-resultaten.
#### json
```json
{
  "indicator": "geonovum-labs.ggo.score.luchtkwaliteit-pm10",
  "resultType": "score",
  "theme": "lucht",
  "healthFunction": "bescherming",
  "projectAreaId": "urn:example:ggo:plangebied:pm10-001",
  "areaType": "groenstedelijk",
  "score": 8.0,
  "qualityLevel": "basis",
  "calculatedAt": "2026-12-04T11:00:00Z",
  "method": "GGO-classificatie: som(aantal × deelscore) / som(aantal), begrensd op 0–10; regels herleidbaar via observations[].classificationRule.",
  "observations": [
    {
      "observationId": "pm10-observation-1",
      "staObservationId": "pm10-observation-1",
      "staSelfLink": "https://example.org/v1.1/Observations(%27pm10-observation-1%27)",
      "phenomenonTime": "2026-12-04T10:30:00Z",
      "resultTime": "2026-12-04T10:35:00Z",
      "datastreamId": "pm10-jaargemiddelde",
      "datastreamLink": "https://example.org/v1.1/Observations(%27pm10-observation-1%27)/Datastream",
      "featureOfInterestLink": "https://example.org/v1.1/Observations(%27pm10-observation-1%27)/FeatureOfInterest",
      "metric": "jaargemiddelde PM10",
      "value": 15.2,
      "unit": "µg/m³",
      "unitDefinition": "https://qudt.org/vocab/unit/MicroGM-PER-M3",
      "class": "15-20",
      "count": 1,
      "classificationRule": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#luchtkwaliteit-pm10-15-20",
      "partialScore": 8
    }
  ],
  "sourceData": [
    {
      "title": "Synthetische SensorThings Observation voor de GGO-featuredemo",
      "version": "0.4",
      "retrievedAt": "2026-12-04T11:00:00Z"
    }
  ],
  "scenario": "feature-demo",
  "remarks": "Niet gebruiken voor besluitvorming."
}

```

#### jsonld
```jsonld
{
  "@context": "https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/score/luchtkwaliteit-pm10/context.jsonld",
  "indicator": "geonovum-labs.ggo.score.luchtkwaliteit-pm10",
  "resultType": "score",
  "theme": "lucht",
  "healthFunction": "bescherming",
  "projectAreaId": "urn:example:ggo:plangebied:pm10-001",
  "areaType": "groenstedelijk",
  "score": 8.0,
  "qualityLevel": "basis",
  "calculatedAt": "2026-12-04T11:00:00Z",
  "method": "GGO-classificatie: som(aantal \u00d7 deelscore) / som(aantal), begrensd op 0\u201310; regels herleidbaar via observations[].classificationRule.",
  "observations": [
    {
      "observationId": "pm10-observation-1",
      "staObservationId": "pm10-observation-1",
      "staSelfLink": "https://example.org/v1.1/Observations(%27pm10-observation-1%27)",
      "phenomenonTime": "2026-12-04T10:30:00Z",
      "resultTime": "2026-12-04T10:35:00Z",
      "datastreamId": "pm10-jaargemiddelde",
      "datastreamLink": "https://example.org/v1.1/Observations(%27pm10-observation-1%27)/Datastream",
      "featureOfInterestLink": "https://example.org/v1.1/Observations(%27pm10-observation-1%27)/FeatureOfInterest",
      "metric": "jaargemiddelde PM10",
      "value": 15.2,
      "unit": "\u00b5g/m\u00b3",
      "unitDefinition": "https://qudt.org/vocab/unit/MicroGM-PER-M3",
      "class": "15-20",
      "count": 1,
      "classificationRule": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#luchtkwaliteit-pm10-15-20",
      "partialScore": 8
    }
  ],
  "sourceData": [
    {
      "title": "Synthetische SensorThings Observation voor de GGO-featuredemo",
      "version": "0.4",
      "retrievedAt": "2026-12-04T11:00:00Z"
    }
  ],
  "scenario": "feature-demo",
  "remarks": "Niet gebruiken voor besluitvorming."
}
```

#### ttl
```ttl
@prefix ns1: <http://qudt.org/schema/qudt/> .
@prefix ns2: <https://data.provincie-utrecht.nl/def/ggo#> .
@prefix sosa: <http://www.w3.org/ns/sosa/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

[] ns2:areaType "groenstedelijk" ;
    ns2:calculatedAt "2026-12-04T11:00:00Z" ;
    ns2:healthFunction "bescherming" ;
    ns2:indicator "geonovum-labs.ggo.score.luchtkwaliteit-pm10" ;
    ns2:method "GGO-classificatie: som(aantal × deelscore) / som(aantal), begrensd op 0–10; regels herleidbaar via observations[].classificationRule." ;
    ns2:observations [ ns1:unit <https://qudt.org/vocab/unit/MicroGM-PER-M3> ;
            sosa:hasFeatureOfInterest <https://example.org/v1.1/Observations(%27pm10-observation-1%27)/FeatureOfInterest> ;
            sosa:phenomenonTime "2026-12-04T10:30:00Z" ;
            sosa:resultTime "2026-12-04T10:35:00Z" ;
            ns2:classificationRule "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#luchtkwaliteit-pm10-15-20" ;
            ns2:datastreamId "pm10-jaargemiddelde" ;
            ns2:datastreamLink <https://example.org/v1.1/Observations(%27pm10-observation-1%27)/Datastream> ;
            ns2:observationId "pm10-observation-1" ;
            ns2:partialScore 8 ;
            ns2:staObservationId "pm10-observation-1" ;
            ns2:staSelfLink <https://example.org/v1.1/Observations(%27pm10-observation-1%27)> ] ;
    ns2:projectAreaId "urn:example:ggo:plangebied:pm10-001" ;
    ns2:qualityLevel "basis" ;
    ns2:remarks "Niet gebruiken voor besluitvorming." ;
    ns2:resultType "score" ;
    ns2:scenario "feature-demo" ;
    ns2:score 8e+00 ;
    ns2:sourceData [ ] ;
    ns2:theme "lucht" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: "Luchtkwaliteit \u2013 PM10"
description: Drukt de luchtkwaliteit uit aan de hand van PM10-concentratieklassen
  en de daaraan blootgestelde woningen of populatie.
allOf:
- $ref: https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/score-result/schema.yaml
- type: object
  properties:
    indicator:
      const: geonovum-labs.ggo.score.luchtkwaliteit-pm10
    resultType:
      const: score
    theme:
      const: lucht
    healthFunction:
      const: bescherming
x-bblocks-metadata:
  itemIdentifier: geonovum-labs.ggo.score.luchtkwaliteit-pm10
  register: https://nielshoffmann.github.io/ggo-register/build/register.json
  version: '0.2'
  dateOfLastChange: '2026-12-04'

```

Links to the schema:

* YAML version: [schema.yaml](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/score/luchtkwaliteit-pm10/schema.json)
* JSON version: [schema.json](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/score/luchtkwaliteit-pm10/schema.yaml)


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
[context.jsonld](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/score/luchtkwaliteit-pm10/context.jsonld)


# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/NielsHoffmann/ggo-register](https://github.com/NielsHoffmann/ggo-register)
* Path: `_sources/score/luchtkwaliteit-pm10`

