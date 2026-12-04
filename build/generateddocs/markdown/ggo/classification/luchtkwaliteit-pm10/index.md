
# Ruwe PM10-observatie naar deelscore (Schema)

`geonovum-labs.ggo.classification.luchtkwaliteit-pm10` *v0.4*

Uitvoerbare transformatie van SensorThings jaargemiddelde PM10 observaties in µg/m³ naar een GGO-klasse en deelscore.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# SensorThings PM10-observaties naar GGO-deelscores

Het blok profileert `geonovum-labs.ggo.core.sta-observation-set`. De transformatie `sta-observations-to-partial-scores` leest `result`, `phenomenonTime`, `resultTime`, de uitgewerkte `Datastream.ObservedProperty`, `Datastream.unitOfMeasurement` en de SensorThings-navigatielinks. De uitvoer voldoet aan `geonovum-labs.ggo.core.classified-observation-set`.

De klassegrenzen in `classification.yaml` blijven `under-development` tot inhoudelijke vaststelling.

## Examples

### PM10 SensorThings Observations naar GGO-deelscores
Invoer voor de uitvoerbare classificatietransformatie.
#### json
```json
{
  "indicator": "geonovum-labs.ggo.score.luchtkwaliteit-pm10",
  "theme": "lucht",
  "healthFunction": "bescherming",
  "projectAreaId": "urn:example:ggo:plangebied:pm10-001",
  "areaType": "groenstedelijk",
  "scenario": "feature-demo",
  "calculatedAt": "2026-12-04T11:00:00Z",
  "observations": [
    {
      "@iot.id": "pm10-observation-1",
      "@iot.selfLink": "https://example.org/v1.1/Observations(%27pm10-observation-1%27)",
      "phenomenonTime": "2026-12-04T10:30:00Z",
      "resultTime": "2026-12-04T10:35:00Z",
      "result": 15.2,
      "parameters": {
        "ggo:count": 1
      },
      "Datastream@iot.navigationLink": "https://example.org/v1.1/Observations(%27pm10-observation-1%27)/Datastream",
      "FeatureOfInterest@iot.navigationLink": "https://example.org/v1.1/Observations(%27pm10-observation-1%27)/FeatureOfInterest",
      "Datastream": {
        "@iot.id": "pm10-jaargemiddelde",
        "name": "jaargemiddelde PM10",
        "description": "Synthetische GGO-demodatastream",
        "unitOfMeasurement": {
          "name": "microgram per kubieke meter",
          "symbol": "µg/m³",
          "definition": "https://qudt.org/vocab/unit/MicroGM-PER-M3"
        },
        "ObservedProperty": {
          "@iot.id": "PM10",
          "name": "jaargemiddelde PM10",
          "description": "jaargemiddelde PM10",
          "definition": "https://dd.eionet.europa.eu/vocabulary/aq/pollutant/5"
        }
      }
    }
  ],
  "sourceData": [
    {
      "title": "Synthetische SensorThings Observation voor de GGO-featuredemo",
      "version": "0.4",
      "retrievedAt": "2026-12-04T11:00:00Z"
    }
  ],
  "remarks": "Niet gebruiken voor besluitvorming."
}

```

#### jsonld
```jsonld
{
  "@context": "https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/classification/luchtkwaliteit-pm10/context.jsonld",
  "indicator": "geonovum-labs.ggo.score.luchtkwaliteit-pm10",
  "theme": "lucht",
  "healthFunction": "bescherming",
  "projectAreaId": "urn:example:ggo:plangebied:pm10-001",
  "areaType": "groenstedelijk",
  "scenario": "feature-demo",
  "calculatedAt": "2026-12-04T11:00:00Z",
  "observations": [
    {
      "@iot.id": "pm10-observation-1",
      "@iot.selfLink": "https://example.org/v1.1/Observations(%27pm10-observation-1%27)",
      "phenomenonTime": "2026-12-04T10:30:00Z",
      "resultTime": "2026-12-04T10:35:00Z",
      "result": 15.2,
      "parameters": {
        "ggo:count": 1
      },
      "Datastream@iot.navigationLink": "https://example.org/v1.1/Observations(%27pm10-observation-1%27)/Datastream",
      "FeatureOfInterest@iot.navigationLink": "https://example.org/v1.1/Observations(%27pm10-observation-1%27)/FeatureOfInterest",
      "Datastream": {
        "@iot.id": "pm10-jaargemiddelde",
        "name": "jaargemiddelde PM10",
        "description": "Synthetische GGO-demodatastream",
        "unitOfMeasurement": {
          "name": "microgram per kubieke meter",
          "symbol": "\u00b5g/m\u00b3",
          "definition": "https://qudt.org/vocab/unit/MicroGM-PER-M3"
        },
        "ObservedProperty": {
          "@iot.id": "PM10",
          "name": "jaargemiddelde PM10",
          "description": "jaargemiddelde PM10",
          "definition": "https://dd.eionet.europa.eu/vocabulary/aq/pollutant/5"
        }
      }
    }
  ],
  "sourceData": [
    {
      "title": "Synthetische SensorThings Observation voor de GGO-featuredemo",
      "version": "0.4",
      "retrievedAt": "2026-12-04T11:00:00Z"
    }
  ],
  "remarks": "Niet gebruiken voor besluitvorming."
}
```

#### ttl
```ttl
@prefix ggo: <https://data.provincie-utrecht.nl/def/ggo#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix qudt: <http://qudt.org/schema/qudt/> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix sosa: <http://www.w3.org/ns/sosa/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<file:///github/workspace/PM10> rdfs:isDefinedBy <https://dd.eionet.europa.eu/vocabulary/aq/pollutant/5> .

<file:///github/workspace/pm10-jaargemiddelde> qudt:hasUnit [ qudt:symbol "µg/m³" ;
            rdfs:isDefinedBy <https://qudt.org/vocab/unit/MicroGM-PER-M3> ] ;
    sosa:observedProperty <file:///github/workspace/PM10> .

<file:///github/workspace/pm10-observation-1> sosa:hasSimpleResult 1.52e+01 ;
    sosa:phenomenonTime "2026-12-04T10:30:00Z" ;
    sosa:resultTime "2026-12-04T10:35:00Z" ;
    ggo:datastream <file:///github/workspace/pm10-jaargemiddelde> ;
    ggo:datastreamLink <https://example.org/v1.1/Observations(%27pm10-observation-1%27)/Datastream> ;
    ggo:featureOfInterestLink <https://example.org/v1.1/Observations(%27pm10-observation-1%27)/FeatureOfInterest> ;
    ggo:observationParameters [ ggo:count 1 ] .

[] prov:hadPrimarySource [ ] ;
    sosa:hasMember <file:///github/workspace/pm10-observation-1> ;
    ggo:areaType "groenstedelijk" ;
    ggo:calculatedAt "2026-12-04T11:00:00Z" ;
    ggo:healthFunction "bescherming" ;
    ggo:indicator "geonovum-labs.ggo.score.luchtkwaliteit-pm10" ;
    ggo:projectAreaId "urn:example:ggo:plangebied:pm10-001" ;
    ggo:remarks "Niet gebruiken voor besluitvorming." ;
    ggo:scenario "feature-demo" ;
    ggo:theme "lucht" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: Ruwe PM10-observatie naar deelscore
allOf:
- $ref: https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/sta-observation-set/schema.yaml
- type: object
  properties:
    indicator:
      const: geonovum-labs.ggo.score.luchtkwaliteit-pm10
description: SensorThings Observation-set voor de GGO-classificatie naar PM10-deelscores.
x-bblocks-metadata:
  itemIdentifier: geonovum-labs.ggo.classification.luchtkwaliteit-pm10
  register: https://nielshoffmann.github.io/ggo-register/build/register.json
  version: '0.4'
  dateOfLastChange: '2026-12-04'

```

Links to the schema:

* YAML version: [schema.yaml](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/classification/luchtkwaliteit-pm10/schema.json)
* JSON version: [schema.json](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/classification/luchtkwaliteit-pm10/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "indicator": "ggo:indicator",
    "theme": "ggo:theme",
    "healthFunction": "ggo:healthFunction",
    "projectAreaId": "ggo:projectAreaId",
    "areaType": "ggo:areaType",
    "scenario": "ggo:scenario",
    "calculatedAt": "ggo:calculatedAt",
    "observations": {
      "@context": {
        "@iot.id": "@id",
        "@iot.selfLink": {
          "@id": "ggo:staSelfLink",
          "@type": "@id"
        },
        "parameters": "ggo:observationParameters",
        "phenomenonTime": "sosa:phenomenonTime",
        "result": "sosa:hasSimpleResult",
        "resultQuality": "https://www.w3.org/TR/vocab-ssn/#resultQuality",
        "resultTime": "sosa:resultTime",
        "validTime": "sta:validTime",
        "Datastream@iot.navigationLink": {
          "@id": "ggo:datastreamLink",
          "@type": "@id"
        },
        "FeatureOfInterest@iot.navigationLink": {
          "@id": "ggo:featureOfInterestLink",
          "@type": "@id"
        },
        "Datastream": {
          "@context": {
            "unitOfMeasurement": {
              "@context": {
                "symbol": "qudt:symbol",
                "definition": {
                  "@id": "rdfs:isDefinedBy",
                  "@type": "@id"
                }
              },
              "@id": "qudt:hasUnit"
            },
            "ObservedProperty": {
              "@context": {
                "definition": {
                  "@id": "rdfs:isDefinedBy",
                  "@type": "@id"
                }
              },
              "@id": "sosa:observedProperty"
            }
          },
          "@id": "ggo:datastream"
        }
      },
      "@id": "sosa:hasMember",
      "@container": "@set"
    },
    "sourceData": "prov:hadPrimarySource",
    "remarks": "ggo:remarks",
    "ggo": "https://data.provincie-utrecht.nl/def/ggo#",
    "sosa": "http://www.w3.org/ns/sosa/",
    "prov": "http://www.w3.org/ns/prov#",
    "orel": "http://www.opengis.net/def/rel/",
    "sta": "https://schemas.opengis.org/sta/def/core#",
    "rel": "http://www.iana.org/assignments/relation/",
    "qudt": "http://qudt.org/schema/qudt/",
    "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
    "iot": "http://www.opengis.net/def/iot_sensing/OGC-STA/",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/classification/luchtkwaliteit-pm10/context.jsonld)


# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/NielsHoffmann/ggo-register](https://github.com/NielsHoffmann/ggo-register)
* Path: `_sources/classification/luchtkwaliteit-pm10`

