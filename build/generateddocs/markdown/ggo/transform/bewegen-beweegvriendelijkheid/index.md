
# Observaties naar score – Bewegen – beweegvriendelijkheid (Schema)

`geonovum-labs.ggo.transform.bewegen-beweegvriendelijkheid` *v0.2*

Uitvoerbare, herleidbare transformatie van geclassificeerde observaties naar de GGO-score voor Bewegen – beweegvriendelijkheid.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# Observaties naar score – Bewegen – beweegvriendelijkheid

Dit blok profileert `geonovum-labs.ggo.core.classified-observation-set` voor `geonovum-labs.ggo.score.bewegen-beweegvriendelijkheid` en publiceert de Python-transformatie `observations-to-score`.

De invoer legt per observatie de keten vast:

`observationId` → `class` → `classificationRule` → `partialScore`.

De transformatie berekent de indicatorscore als `Σ(count × partialScore) / Σ(count)`, begrenst de uitkomst op 0–10 en leidt daaruit `qualityLevel` af. De volledige classificatie wordt in het uitvoerobject onder `observations` behouden. Daardoor is iedere bijdrage aan de eindscore controleerbaar.

De waarden in `example.json` zijn fictief. De classificatieregels verwijzen naar de [technische beschrijving](https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html).

## Examples

### Geclassificeerde observaties voor Bewegen – beweegvriendelijkheid
Fictieve aantallen. Elke observatie verwijst expliciet naar de toegepaste tabelregel en bijbehorende deelscore.
#### json
```json
{
  "indicator": "geonovum-labs.ggo.score.bewegen-beweegvriendelijkheid",
  "theme": "bewegen",
  "healthFunction": "bevordering",
  "projectAreaId": "voorbeeld-plangebied",
  "areaType": "buiten-centrum",
  "scenario": "voorbeeldvariant",
  "observedAt": "2026-12-04T10:30:00Z",
  "calculatedAt": "2026-12-04T11:00:00Z",
  "classificationSource": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html",
  "aggregationMethod": "weighted-mean-by-count",
  "observations": [
    {
      "observationId": "bewegen-beweegvriendelijkheid-obs-1",
      "metric": "bewegen-beweegvriendelijkheid",
      "class": "klasse-optimale-kwaliteit",
      "count": 10,
      "classificationRule": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#bewegen-beweegvriendelijkheid-optimale-kwaliteit",
      "partialScore": 10
    },
    {
      "observationId": "bewegen-beweegvriendelijkheid-obs-2",
      "metric": "bewegen-beweegvriendelijkheid",
      "class": "klasse-basiskwaliteit",
      "count": 20,
      "classificationRule": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#bewegen-beweegvriendelijkheid-basiskwaliteit",
      "partialScore": 8
    },
    {
      "observationId": "bewegen-beweegvriendelijkheid-obs-3",
      "metric": "bewegen-beweegvriendelijkheid",
      "class": "klasse-minimale-kwaliteit",
      "count": 10,
      "classificationRule": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#bewegen-beweegvriendelijkheid-minimale-kwaliteit",
      "partialScore": 6
    }
  ],
  "sourceData": [
    {
      "title": "Technische beschrijving GGO",
      "uri": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html",
      "version": "geraadpleegde publieke versie",
      "retrievedAt": "2026-12-04T11:00:00Z"
    }
  ],
  "remarks": "Fictieve aantallen; klasse, deelscore en classificatieregel maken de observatie-naar-scorekoppeling expliciet."
}

```

#### jsonld
```jsonld
{
  "@context": "https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/transform/bewegen-beweegvriendelijkheid/context.jsonld",
  "indicator": "geonovum-labs.ggo.score.bewegen-beweegvriendelijkheid",
  "theme": "bewegen",
  "healthFunction": "bevordering",
  "projectAreaId": "voorbeeld-plangebied",
  "areaType": "buiten-centrum",
  "scenario": "voorbeeldvariant",
  "observedAt": "2026-12-04T10:30:00Z",
  "calculatedAt": "2026-12-04T11:00:00Z",
  "classificationSource": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html",
  "aggregationMethod": "weighted-mean-by-count",
  "observations": [
    {
      "observationId": "bewegen-beweegvriendelijkheid-obs-1",
      "metric": "bewegen-beweegvriendelijkheid",
      "class": "klasse-optimale-kwaliteit",
      "count": 10,
      "classificationRule": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#bewegen-beweegvriendelijkheid-optimale-kwaliteit",
      "partialScore": 10
    },
    {
      "observationId": "bewegen-beweegvriendelijkheid-obs-2",
      "metric": "bewegen-beweegvriendelijkheid",
      "class": "klasse-basiskwaliteit",
      "count": 20,
      "classificationRule": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#bewegen-beweegvriendelijkheid-basiskwaliteit",
      "partialScore": 8
    },
    {
      "observationId": "bewegen-beweegvriendelijkheid-obs-3",
      "metric": "bewegen-beweegvriendelijkheid",
      "class": "klasse-minimale-kwaliteit",
      "count": 10,
      "classificationRule": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#bewegen-beweegvriendelijkheid-minimale-kwaliteit",
      "partialScore": 6
    }
  ],
  "sourceData": [
    {
      "title": "Technische beschrijving GGO",
      "uri": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html",
      "version": "geraadpleegde publieke versie",
      "retrievedAt": "2026-12-04T11:00:00Z"
    }
  ],
  "remarks": "Fictieve aantallen; klasse, deelscore en classificatieregel maken de observatie-naar-scorekoppeling expliciet."
}
```

#### ttl
```ttl
@prefix ns1: <https://data.provincie-utrecht.nl/def/ggo#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix sosa: <http://www.w3.org/ns/sosa/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<file:///github/workspace/bewegen-beweegvriendelijkheid-obs-1> prov:wasDerivedFrom "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#bewegen-beweegvriendelijkheid-optimale-kwaliteit" ;
    sosa:observedProperty "bewegen-beweegvriendelijkheid" ;
    ns1:count 10 ;
    ns1:observationClass "klasse-optimale-kwaliteit" ;
    ns1:partialScore 10 .

<file:///github/workspace/bewegen-beweegvriendelijkheid-obs-2> prov:wasDerivedFrom "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#bewegen-beweegvriendelijkheid-basiskwaliteit" ;
    sosa:observedProperty "bewegen-beweegvriendelijkheid" ;
    ns1:count 20 ;
    ns1:observationClass "klasse-basiskwaliteit" ;
    ns1:partialScore 8 .

<file:///github/workspace/bewegen-beweegvriendelijkheid-obs-3> prov:wasDerivedFrom "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#bewegen-beweegvriendelijkheid-minimale-kwaliteit" ;
    sosa:observedProperty "bewegen-beweegvriendelijkheid" ;
    ns1:count 10 ;
    ns1:observationClass "klasse-minimale-kwaliteit" ;
    ns1:partialScore 6 .

[] prov:hadPrimarySource [ ],
        "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html" ;
    sosa:hasMember <file:///github/workspace/bewegen-beweegvriendelijkheid-obs-1>,
        <file:///github/workspace/bewegen-beweegvriendelijkheid-obs-2>,
        <file:///github/workspace/bewegen-beweegvriendelijkheid-obs-3> ;
    sosa:resultTime "2026-12-04T10:30:00Z" ;
    ns1:aggregationMethod "weighted-mean-by-count" ;
    ns1:areaType "buiten-centrum" ;
    ns1:calculatedAt "2026-12-04T11:00:00Z" ;
    ns1:healthFunction "bevordering" ;
    ns1:indicator "geonovum-labs.ggo.score.bewegen-beweegvriendelijkheid" ;
    ns1:projectAreaId "voorbeeld-plangebied" ;
    ns1:scenario "voorbeeldvariant" ;
    ns1:theme "bewegen" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: "Observaties naar score \u2013 Bewegen \u2013 beweegvriendelijkheid"
allOf:
- $ref: https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/classified-observation-set/schema.yaml
- type: object
  properties:
    indicator:
      const: geonovum-labs.ggo.score.bewegen-beweegvriendelijkheid
    theme:
      const: bewegen
    healthFunction:
      const: bevordering
x-bblocks-metadata:
  itemIdentifier: geonovum-labs.ggo.transform.bewegen-beweegvriendelijkheid
  register: https://nielshoffmann.github.io/ggo-register/build/register.json
  version: '0.2'
  dateOfLastChange: '2026-12-04'

```

Links to the schema:

* YAML version: [schema.yaml](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/transform/bewegen-beweegvriendelijkheid/schema.json)
* JSON version: [schema.json](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/transform/bewegen-beweegvriendelijkheid/schema.yaml)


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
[context.jsonld](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/transform/bewegen-beweegvriendelijkheid/context.jsonld)


# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/NielsHoffmann/ggo-register](https://github.com/NielsHoffmann/ggo-register)
* Path: `_sources/transform/bewegen-beweegvriendelijkheid`

