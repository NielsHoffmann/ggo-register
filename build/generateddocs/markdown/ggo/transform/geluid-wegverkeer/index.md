
# Observaties naar score – Geluid – wegverkeer (Schema)

`geonovum-labs.ggo.transform.geluid-wegverkeer` *v0.2*

Uitvoerbare, herleidbare transformatie van geclassificeerde observaties naar de GGO-score voor Geluid – wegverkeer.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# Observaties naar score – Geluid – wegverkeer

Dit blok profileert `geonovum-labs.ggo.core.classified-observation-set` voor `geonovum-labs.ggo.score.geluid-wegverkeer` en publiceert de Python-transformatie `observations-to-score`.

De invoer legt per observatie de keten vast:

`observationId` → `class` → `classificationRule` → `partialScore`.

De transformatie berekent de indicatorscore als `Σ(count × partialScore) / Σ(count)`, begrenst de uitkomst op 0–10 en leidt daaruit `qualityLevel` af. De volledige classificatie wordt in het uitvoerobject onder `observations` behouden. Daardoor is iedere bijdrage aan de eindscore controleerbaar.

De waarden in `example.json` zijn fictief. De classificatieregels verwijzen naar de [technische beschrijving](https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html).

## Examples

### Geclassificeerde observaties voor Geluid – wegverkeer
Fictieve aantallen. Elke observatie verwijst expliciet naar de toegepaste tabelregel en bijbehorende deelscore.
#### json
```json
{
  "indicator": "geonovum-labs.ggo.score.geluid-wegverkeer",
  "theme": "geluid",
  "healthFunction": "bescherming",
  "projectAreaId": "voorbeeld-plangebied",
  "areaType": "buiten-centrum",
  "scenario": "voorbeeldvariant",
  "observedAt": "2026-12-04T10:30:00Z",
  "calculatedAt": "2026-12-04T11:00:00Z",
  "classificationSource": "https://geo.provincie-utrecht.nl/publiek/documenten/Tygron/Handleiding%20GGO/Technische%20beschrijving%20data%20icm%20GGO%20indicatoren.htm",
  "aggregationMethod": "weighted-mean-by-count",
  "observations": [
    {
      "observationId": "weg-obs-1",
      "metric": "Lden",
      "value": 42.5,
      "unit": "dB",
      "class": "40-45",
      "count": 10,
      "classificationRule": "https://geo.provincie-utrecht.nl/publiek/documenten/Tygron/Handleiding%20GGO/Technische%20beschrijving%20data%20icm%20GGO%20indicatoren.htm#3.1-row-40-45",
      "partialScore": 9
    },
    {
      "observationId": "weg-obs-2",
      "metric": "Lden",
      "value": 47.5,
      "unit": "dB",
      "class": "45-50",
      "count": 20,
      "classificationRule": "https://geo.provincie-utrecht.nl/publiek/documenten/Tygron/Handleiding%20GGO/Technische%20beschrijving%20data%20icm%20GGO%20indicatoren.htm#3.1-row-45-50",
      "partialScore": 7.5
    },
    {
      "observationId": "weg-obs-3",
      "metric": "Lden",
      "value": 52.5,
      "unit": "dB",
      "class": "50-55",
      "count": 10,
      "classificationRule": "https://geo.provincie-utrecht.nl/publiek/documenten/Tygron/Handleiding%20GGO/Technische%20beschrijving%20data%20icm%20GGO%20indicatoren.htm#3.1-row-50-55",
      "partialScore": 6
    }
  ],
  "sourceData": [
    {
      "title": "Technische beschrijving toepassing Template Gezonde Gebiedsontwikkeling, versie januari 2023",
      "uri": "https://geo.provincie-utrecht.nl/publiek/documenten/Tygron/Handleiding%20GGO/Technische%20beschrijving%20data%20icm%20GGO%20indicatoren.htm",
      "version": "januari 2023",
      "retrievedAt": "2026-12-04T11:00:00Z"
    }
  ],
  "remarks": "Fictieve aantallen; klasse, deelscore en classificatieregel maken de observatie-naar-scorekoppeling expliciet."
}

```

#### jsonld
```jsonld
{
  "@context": "https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/transform/geluid-wegverkeer/context.jsonld",
  "indicator": "geonovum-labs.ggo.score.geluid-wegverkeer",
  "theme": "geluid",
  "healthFunction": "bescherming",
  "projectAreaId": "voorbeeld-plangebied",
  "areaType": "buiten-centrum",
  "scenario": "voorbeeldvariant",
  "observedAt": "2026-12-04T10:30:00Z",
  "calculatedAt": "2026-12-04T11:00:00Z",
  "classificationSource": "https://geo.provincie-utrecht.nl/publiek/documenten/Tygron/Handleiding%20GGO/Technische%20beschrijving%20data%20icm%20GGO%20indicatoren.htm",
  "aggregationMethod": "weighted-mean-by-count",
  "observations": [
    {
      "observationId": "weg-obs-1",
      "metric": "Lden",
      "value": 42.5,
      "unit": "dB",
      "class": "40-45",
      "count": 10,
      "classificationRule": "https://geo.provincie-utrecht.nl/publiek/documenten/Tygron/Handleiding%20GGO/Technische%20beschrijving%20data%20icm%20GGO%20indicatoren.htm#3.1-row-40-45",
      "partialScore": 9
    },
    {
      "observationId": "weg-obs-2",
      "metric": "Lden",
      "value": 47.5,
      "unit": "dB",
      "class": "45-50",
      "count": 20,
      "classificationRule": "https://geo.provincie-utrecht.nl/publiek/documenten/Tygron/Handleiding%20GGO/Technische%20beschrijving%20data%20icm%20GGO%20indicatoren.htm#3.1-row-45-50",
      "partialScore": 7.5
    },
    {
      "observationId": "weg-obs-3",
      "metric": "Lden",
      "value": 52.5,
      "unit": "dB",
      "class": "50-55",
      "count": 10,
      "classificationRule": "https://geo.provincie-utrecht.nl/publiek/documenten/Tygron/Handleiding%20GGO/Technische%20beschrijving%20data%20icm%20GGO%20indicatoren.htm#3.1-row-50-55",
      "partialScore": 6
    }
  ],
  "sourceData": [
    {
      "title": "Technische beschrijving toepassing Template Gezonde Gebiedsontwikkeling, versie januari 2023",
      "uri": "https://geo.provincie-utrecht.nl/publiek/documenten/Tygron/Handleiding%20GGO/Technische%20beschrijving%20data%20icm%20GGO%20indicatoren.htm",
      "version": "januari 2023",
      "retrievedAt": "2026-12-04T11:00:00Z"
    }
  ],
  "remarks": "Fictieve aantallen; klasse, deelscore en classificatieregel maken de observatie-naar-scorekoppeling expliciet."
}
```

#### ttl
```ttl
@prefix ns1: <http://qudt.org/schema/qudt/> .
@prefix ns2: <https://data.provincie-utrecht.nl/def/ggo#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix sosa: <http://www.w3.org/ns/sosa/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<file:///github/workspace/weg-obs-1> ns1:unit "dB" ;
    prov:wasDerivedFrom "https://geo.provincie-utrecht.nl/publiek/documenten/Tygron/Handleiding%20GGO/Technische%20beschrijving%20data%20icm%20GGO%20indicatoren.htm#3.1-row-40-45" ;
    sosa:hasSimpleResult 4.25e+01 ;
    sosa:observedProperty "Lden" ;
    ns2:count 10 ;
    ns2:observationClass "40-45" ;
    ns2:partialScore 9 .

<file:///github/workspace/weg-obs-2> ns1:unit "dB" ;
    prov:wasDerivedFrom "https://geo.provincie-utrecht.nl/publiek/documenten/Tygron/Handleiding%20GGO/Technische%20beschrijving%20data%20icm%20GGO%20indicatoren.htm#3.1-row-45-50" ;
    sosa:hasSimpleResult 4.75e+01 ;
    sosa:observedProperty "Lden" ;
    ns2:count 20 ;
    ns2:observationClass "45-50" ;
    ns2:partialScore 7.5e+00 .

<file:///github/workspace/weg-obs-3> ns1:unit "dB" ;
    prov:wasDerivedFrom "https://geo.provincie-utrecht.nl/publiek/documenten/Tygron/Handleiding%20GGO/Technische%20beschrijving%20data%20icm%20GGO%20indicatoren.htm#3.1-row-50-55" ;
    sosa:hasSimpleResult 5.25e+01 ;
    sosa:observedProperty "Lden" ;
    ns2:count 10 ;
    ns2:observationClass "50-55" ;
    ns2:partialScore 6 .

[] prov:hadPrimarySource [ ],
        "https://geo.provincie-utrecht.nl/publiek/documenten/Tygron/Handleiding%20GGO/Technische%20beschrijving%20data%20icm%20GGO%20indicatoren.htm" ;
    sosa:hasMember <file:///github/workspace/weg-obs-1>,
        <file:///github/workspace/weg-obs-2>,
        <file:///github/workspace/weg-obs-3> ;
    sosa:resultTime "2026-12-04T10:30:00Z" ;
    ns2:aggregationMethod "weighted-mean-by-count" ;
    ns2:areaType "buiten-centrum" ;
    ns2:calculatedAt "2026-12-04T11:00:00Z" ;
    ns2:healthFunction "bescherming" ;
    ns2:indicator "geonovum-labs.ggo.score.geluid-wegverkeer" ;
    ns2:projectAreaId "voorbeeld-plangebied" ;
    ns2:scenario "voorbeeldvariant" ;
    ns2:theme "geluid" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: "Observaties naar score \u2013 Geluid \u2013 wegverkeer"
allOf:
- $ref: https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/core/classified-observation-set/schema.yaml
- type: object
  properties:
    indicator:
      const: geonovum-labs.ggo.score.geluid-wegverkeer
    theme:
      const: geluid
    healthFunction:
      const: bescherming
x-bblocks-metadata:
  itemIdentifier: geonovum-labs.ggo.transform.geluid-wegverkeer
  register: https://nielshoffmann.github.io/ggo-register/build/register.json
  version: '0.2'
  dateOfLastChange: '2026-12-04'

```

Links to the schema:

* YAML version: [schema.yaml](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/transform/geluid-wegverkeer/schema.json)
* JSON version: [schema.json](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/transform/geluid-wegverkeer/schema.yaml)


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
[context.jsonld](https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/transform/geluid-wegverkeer/context.jsonld)


# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/NielsHoffmann/ggo-register](https://github.com/NielsHoffmann/ggo-register)
* Path: `_sources/transform/geluid-wegverkeer`

