
# Ruwe PM10-observatie naar deelscore (Schema)

`geonovum-labs.ggo.classification.luchtkwaliteit-pm10` *v0.3*

Uitvoerbare transformatie van ruwe jaargemiddelde PM10 observaties in µg/m³ naar een GGO-klasse en deelscore.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# Ruwe PM10-observatie naar deelscore

Dit blok accepteert `geonovum-labs.ggo.core.raw-observation-set` en levert `geonovum-labs.ggo.core.classified-observation-set`. De bestaande transform `geonovum-labs.ggo.transform.luchtkwaliteit-pm10` aggregeert de uitvoer naar een indicatorscore.

| Regel | Concentratie | Deelscore | Kwaliteitsniveau |
|---|---:|---:|---|
| `lt-15` | < 15 µg/m³ | 10 | optimum |
| `15-20` | 15 tot < 20 µg/m³ | 8 | basis |
| `20-40` | 20 tot < 40 µg/m³ | 6 | minimum |
| `gte-40` | ≥ 40 µg/m³ | 0 | onder-minimum |

Een invoer van **15.2 µg/m³** levert klasse **`15-20`** en deelscore **8**.

De grenzen staan in `classification.yaml`. Het blok is `under-development`; laat grenzen en regelidentificaties inhoudelijk vaststellen vóór productiegebruik.

## Examples

### Classificatie van 15.2 µg/m³ PM10
De transformatie voegt klasse, regelherkomst en deelscore toe.
#### json
```json
{
  "indicator": "geonovum-labs.ggo.score.luchtkwaliteit-pm10",
  "projectAreaId": "voorbeeld-plangebied",
  "areaType": "buiten-centrum",
  "scenario": "feature-demo",
  "observedAt": "2026-12-04T10:30:00Z",
  "calculatedAt": "2026-12-04T11:00:00Z",
  "observations": [
    {
      "value": 15.2,
      "unit": "µg/m³"
    }
  ],
  "sourceData": [
    {
      "title": "Synthetische observatie voor de GGO-featuredemo",
      "version": "0.3",
      "retrievedAt": "2026-12-04T11:00:00Z"
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": "https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/classification/luchtkwaliteit-pm10/context.jsonld",
  "indicator": "geonovum-labs.ggo.score.luchtkwaliteit-pm10",
  "projectAreaId": "voorbeeld-plangebied",
  "areaType": "buiten-centrum",
  "scenario": "feature-demo",
  "observedAt": "2026-12-04T10:30:00Z",
  "calculatedAt": "2026-12-04T11:00:00Z",
  "observations": [
    {
      "value": 15.2,
      "unit": "\u00b5g/m\u00b3"
    }
  ],
  "sourceData": [
    {
      "title": "Synthetische observatie voor de GGO-featuredemo",
      "version": "0.3",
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

[] prov:hadPrimarySource [ ] ;
    sosa:hasMember [ ns1:unit "µg/m³" ;
            sosa:hasSimpleResult 1.52e+01 ] ;
    sosa:resultTime "2026-12-04T10:30:00Z" ;
    ns2:areaType "buiten-centrum" ;
    ns2:calculatedAt "2026-12-04T11:00:00Z" ;
    ns2:indicator "geonovum-labs.ggo.score.luchtkwaliteit-pm10" ;
    ns2:projectAreaId "voorbeeld-plangebied" ;
    ns2:scenario "feature-demo" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: Ruwe PM10-observatie naar deelscore
allOf:
- $ref: https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/raw-observation-set/schema.yaml
- type: object
  properties:
    indicator:
      const: geonovum-labs.ggo.score.luchtkwaliteit-pm10
x-bblocks-metadata:
  itemIdentifier: geonovum-labs.ggo.classification.luchtkwaliteit-pm10
  register: https://nielshoffmann.github.io/ggo-register/build/register.json
  version: '0.3'
  dateOfLastChange: '2026-12-04'

```

Links to the schema:

* YAML version: [schema.yaml](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/classification/luchtkwaliteit-pm10/schema.json)
* JSON version: [schema.json](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/classification/luchtkwaliteit-pm10/schema.yaml)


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
[context.jsonld](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/classification/luchtkwaliteit-pm10/context.jsonld)


# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/NielsHoffmann/ggo-register](https://github.com/NielsHoffmann/ggo-register)
* Path: `_sources/classification/luchtkwaliteit-pm10`

