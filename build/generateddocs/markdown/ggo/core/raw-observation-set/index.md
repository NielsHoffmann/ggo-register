
# GGO-set van ruwe observaties (compatibiliteitsalias) (Schema)

`geonovum-labs.ggo.core.raw-observation-set` *v0.4*

Compatibiliteitsidentifier voor de SensorThings-gebaseerde observatieset; nieuwe implementaties gebruiken core.sta-observation-set.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# GGO-set van ruwe observaties — compatibiliteitsalias

Deze identifier blijft bestaan voor afnemers van release 0.3, maar verwijst vanaf 0.4 naar `geonovum-labs.ggo.core.sta-observation-set`. De oude platte `{value, unit}`-items zijn niet langer het canonieke invoermodel.

## Examples

### SensorThings-invoer via de compatibiliteitsidentifier
Zelfde gegevensmodel als core.sta-observation-set.
#### json
```json
{
  "indicator": "geonovum-labs.ggo.score.luchtkwaliteit-no2",
  "theme": "lucht",
  "healthFunction": "bescherming",
  "projectAreaId": "urn:example:ggo:plangebied:no2-001",
  "areaType": "buiten-centrum",
  "scenario": "feature-demo",
  "calculatedAt": "2026-12-04T11:00:00Z",
  "observations": [
    {
      "@iot.id": "no2-observation-1",
      "@iot.selfLink": "https://example.org/v1.1/Observations(%27no2-observation-1%27)",
      "phenomenonTime": "2026-12-04T10:30:00Z",
      "resultTime": "2026-12-04T10:35:00Z",
      "result": 18.5,
      "parameters": {
        "ggo:count": 1
      },
      "Datastream@iot.navigationLink": "https://example.org/v1.1/Observations('no2-observation-1')/Datastream",
      "FeatureOfInterest@iot.navigationLink": "https://example.org/v1.1/Observations('no2-observation-1')/FeatureOfInterest",
      "Datastream": {
        "@iot.id": "no2-jaargemiddelde",
        "name": "NO₂-jaargemiddelde",
        "description": "Synthetische GGO-demodatastream",
        "unitOfMeasurement": {
          "name": "microgram per kubieke meter",
          "symbol": "µg/m³",
          "definition": "https://qudt.org/vocab/unit/MicroGM-PER-M3"
        },
        "ObservedProperty": {
          "@iot.id": "NO2",
          "name": "jaargemiddelde NO₂",
          "description": "Stikstofdioxideconcentratie",
          "definition": "https://dd.eionet.europa.eu/vocabulary/aq/pollutant/8"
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
  "@context": "https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/raw-observation-set/context.jsonld",
  "indicator": "geonovum-labs.ggo.score.luchtkwaliteit-no2",
  "theme": "lucht",
  "healthFunction": "bescherming",
  "projectAreaId": "urn:example:ggo:plangebied:no2-001",
  "areaType": "buiten-centrum",
  "scenario": "feature-demo",
  "calculatedAt": "2026-12-04T11:00:00Z",
  "observations": [
    {
      "@iot.id": "no2-observation-1",
      "@iot.selfLink": "https://example.org/v1.1/Observations(%27no2-observation-1%27)",
      "phenomenonTime": "2026-12-04T10:30:00Z",
      "resultTime": "2026-12-04T10:35:00Z",
      "result": 18.5,
      "parameters": {
        "ggo:count": 1
      },
      "Datastream@iot.navigationLink": "https://example.org/v1.1/Observations('no2-observation-1')/Datastream",
      "FeatureOfInterest@iot.navigationLink": "https://example.org/v1.1/Observations('no2-observation-1')/FeatureOfInterest",
      "Datastream": {
        "@iot.id": "no2-jaargemiddelde",
        "name": "NO\u2082-jaargemiddelde",
        "description": "Synthetische GGO-demodatastream",
        "unitOfMeasurement": {
          "name": "microgram per kubieke meter",
          "symbol": "\u00b5g/m\u00b3",
          "definition": "https://qudt.org/vocab/unit/MicroGM-PER-M3"
        },
        "ObservedProperty": {
          "@iot.id": "NO2",
          "name": "jaargemiddelde NO\u2082",
          "description": "Stikstofdioxideconcentratie",
          "definition": "https://dd.eionet.europa.eu/vocabulary/aq/pollutant/8"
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

<file:///github/workspace/NO2> rdfs:isDefinedBy <https://dd.eionet.europa.eu/vocabulary/aq/pollutant/8> .

<file:///github/workspace/no2-jaargemiddelde> qudt:hasUnit [ qudt:symbol "µg/m³" ;
            rdfs:isDefinedBy <https://qudt.org/vocab/unit/MicroGM-PER-M3> ] ;
    sosa:observedProperty <file:///github/workspace/NO2> .

<file:///github/workspace/no2-observation-1> sosa:hasSimpleResult 1.85e+01 ;
    sosa:phenomenonTime "2026-12-04T10:30:00Z" ;
    sosa:resultTime "2026-12-04T10:35:00Z" ;
    ggo:datastream <file:///github/workspace/no2-jaargemiddelde> ;
    ggo:datastreamLink <https://example.org/v1.1/Observations('no2-observation-1')/Datastream> ;
    ggo:featureOfInterestLink <https://example.org/v1.1/Observations('no2-observation-1')/FeatureOfInterest> ;
    ggo:observationParameters [ ggo:count 1 ] .

[] prov:hadPrimarySource [ ] ;
    sosa:hasMember <file:///github/workspace/no2-observation-1> ;
    ggo:areaType "buiten-centrum" ;
    ggo:calculatedAt "2026-12-04T11:00:00Z" ;
    ggo:healthFunction "bescherming" ;
    ggo:indicator "geonovum-labs.ggo.score.luchtkwaliteit-no2" ;
    ggo:projectAreaId "urn:example:ggo:plangebied:no2-001" ;
    ggo:remarks "Niet gebruiken voor besluitvorming." ;
    ggo:scenario "feature-demo" ;
    ggo:theme "lucht" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: GGO-set van ruwe observaties (compatibiliteitsalias)
$ref: https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/sta-observation-set/schema.yaml
x-jsonld-extra-terms:
  indicator: https://data.provincie-utrecht.nl/def/ggo#indicator
  theme: https://data.provincie-utrecht.nl/def/ggo#theme
  healthFunction: https://data.provincie-utrecht.nl/def/ggo#healthFunction
  projectAreaId: https://data.provincie-utrecht.nl/def/ggo#projectAreaId
  areaType: https://data.provincie-utrecht.nl/def/ggo#areaType
  scenario: https://data.provincie-utrecht.nl/def/ggo#scenario
  calculatedAt: https://data.provincie-utrecht.nl/def/ggo#calculatedAt
  observations:
    x-jsonld-id: http://www.w3.org/ns/sosa/hasMember
    x-jsonld-container: '@set'
  sourceData: http://www.w3.org/ns/prov#hadPrimarySource
  remarks: https://data.provincie-utrecht.nl/def/ggo#remarks
x-jsonld-prefixes:
  ggo: https://data.provincie-utrecht.nl/def/ggo#
  sosa: http://www.w3.org/ns/sosa/
  prov: http://www.w3.org/ns/prov#
x-bblocks-metadata:
  itemIdentifier: geonovum-labs.ggo.core.raw-observation-set
  register: https://nielshoffmann.github.io/ggo-register/build/register.json
  version: '0.4'
  dateOfLastChange: '2026-12-04'

```

Links to the schema:

* YAML version: [schema.yaml](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/raw-observation-set/schema.json)
* JSON version: [schema.json](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/raw-observation-set/schema.yaml)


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
[context.jsonld](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/raw-observation-set/context.jsonld)


# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/NielsHoffmann/ggo-register](https://github.com/NielsHoffmann/ggo-register)
* Path: `_sources/core/raw-observation-set`

