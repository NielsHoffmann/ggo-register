
# Observaties naar score – Luchtkwaliteit – PM10 (Schema)

`geonovum-labs.ggo.transform.luchtkwaliteit-pm10` *v0.4*

Uitvoerbare, herleidbare transformatie van geclassificeerde observaties naar de GGO-score voor Luchtkwaliteit – PM10.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# Observaties naar score – Luchtkwaliteit – PM10

De ruwe meetwaarde wordt eerst geclassificeerd door `geonovum-labs.ggo.classification.luchtkwaliteit-pm10`. De uitvoer daarvan is de invoer van dit aggregatieblok.

Dit blok profileert `geonovum-labs.ggo.core.classified-observation-set` voor `geonovum-labs.ggo.score.luchtkwaliteit-pm10` en publiceert de Python-transformatie `observations-to-score`.

De invoer legt per observatie de keten vast:

`observationId` → `class` → `classificationRule` → `partialScore`.

De transformatie berekent de indicatorscore als `Σ(count × partialScore) / Σ(count)`, begrenst de uitkomst op 0–10 en leidt daaruit `qualityLevel` af. De volledige classificatie wordt in het uitvoerobject onder `observations` behouden. Daardoor is iedere bijdrage aan de eindscore controleerbaar.

De waarden in `example.json` zijn fictief. De classificatieregels verwijzen naar de [technische beschrijving](https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html).

## Examples

### Geclassificeerde observaties voor Luchtkwaliteit – PM10
Fictieve aantallen. Elke observatie verwijst expliciet naar de toegepaste tabelregel en bijbehorende deelscore.
#### json
```json
{
  "indicator": "geonovum-labs.ggo.score.luchtkwaliteit-pm10",
  "theme": "lucht",
  "healthFunction": "bescherming",
  "projectAreaId": "urn:example:ggo:plangebied:pm10-001",
  "areaType": "groenstedelijk",
  "observedAt": "2026-12-04T10:30:00Z",
  "calculatedAt": "2026-12-04T11:00:00Z",
  "classificationSource": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html",
  "aggregationMethod": "weighted-mean-by-count",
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
  "@context": "https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/transform/luchtkwaliteit-pm10/context.jsonld",
  "indicator": "geonovum-labs.ggo.score.luchtkwaliteit-pm10",
  "theme": "lucht",
  "healthFunction": "bescherming",
  "projectAreaId": "urn:example:ggo:plangebied:pm10-001",
  "areaType": "groenstedelijk",
  "observedAt": "2026-12-04T10:30:00Z",
  "calculatedAt": "2026-12-04T11:00:00Z",
  "classificationSource": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html",
  "aggregationMethod": "weighted-mean-by-count",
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
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix sosa: <http://www.w3.org/ns/sosa/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<file:///github/workspace/pm10-observation-1> ns1:unit <https://qudt.org/vocab/unit/MicroGM-PER-M3>,
        "µg/m³" ;
    prov:wasDerivedFrom "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#luchtkwaliteit-pm10-15-20" ;
    sosa:hasFeatureOfInterest <https://example.org/v1.1/Observations(%27pm10-observation-1%27)/FeatureOfInterest> ;
    sosa:hasSimpleResult 1.52e+01 ;
    sosa:observedProperty "jaargemiddelde PM10" ;
    sosa:phenomenonTime "2026-12-04T10:30:00Z" ;
    sosa:resultTime "2026-12-04T10:35:00Z" ;
    ns2:count 1 ;
    ns2:datastreamId "pm10-jaargemiddelde" ;
    ns2:datastreamLink <https://example.org/v1.1/Observations(%27pm10-observation-1%27)/Datastream> ;
    ns2:observationClass "15-20" ;
    ns2:partialScore 8 ;
    ns2:staObservationId "pm10-observation-1" ;
    ns2:staSelfLink <https://example.org/v1.1/Observations(%27pm10-observation-1%27)> .

[] prov:hadPrimarySource [ ],
        "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html" ;
    sosa:hasMember <file:///github/workspace/pm10-observation-1> ;
    sosa:resultTime "2026-12-04T10:30:00Z" ;
    ns2:aggregationMethod "weighted-mean-by-count" ;
    ns2:areaType "groenstedelijk" ;
    ns2:calculatedAt "2026-12-04T11:00:00Z" ;
    ns2:healthFunction "bescherming" ;
    ns2:indicator "geonovum-labs.ggo.score.luchtkwaliteit-pm10" ;
    ns2:projectAreaId "urn:example:ggo:plangebied:pm10-001" ;
    ns2:scenario "feature-demo" ;
    ns2:theme "lucht" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: "Observaties naar score \u2013 Luchtkwaliteit \u2013 PM10"
allOf:
- $ref: https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/classified-observation-set/schema.yaml
- type: object
  properties:
    indicator:
      const: geonovum-labs.ggo.score.luchtkwaliteit-pm10
    theme:
      const: lucht
    healthFunction:
      const: bescherming
x-bblocks-metadata:
  itemIdentifier: geonovum-labs.ggo.transform.luchtkwaliteit-pm10
  register: https://nielshoffmann.github.io/ggo-register/build/register.json
  version: '0.4'
  dateOfLastChange: '2026-12-04'

```

Links to the schema:

* YAML version: [schema.yaml](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/transform/luchtkwaliteit-pm10/schema.json)
* JSON version: [schema.json](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/transform/luchtkwaliteit-pm10/schema.yaml)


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
[context.jsonld](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/transform/luchtkwaliteit-pm10/context.jsonld)


# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/NielsHoffmann/ggo-register](https://github.com/NielsHoffmann/ggo-register)
* Path: `_sources/transform/luchtkwaliteit-pm10`

