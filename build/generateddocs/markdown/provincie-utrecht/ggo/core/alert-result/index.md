
# GGO-alert-resultaat (Schema)

`nl.provincie-utrecht.ggo.core.alert-result` *v0.1*

Generiek gegevensmodel voor een GGO-alert die door ruimtelijke overlap of een andere indicatorregel wordt geactiveerd.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# GGO-alert-resultaat

Generiek resultaatmodel voor een GGO-alert. Alerts zijn kwaliteitsaspecten waarvoor geen rapportcijfer wordt berekend, maar die als kader bij planontwikkeling moeten worden betrokken. In de technische toepassing worden alerts veelal geactiveerd wanneer het plangebied een relevante contour, zone of kaartlaag raakt.

Een `active: true` is een signaal voor nadere beoordeling en is op zichzelf geen juridisch oordeel. De concrete bronlaag, regeltekst, versie en eventuele overlap kunnen in het resultaat worden vastgelegd.

Bronnen: [GGO-methodiek](https://geo.provincie-utrecht.nl/publiek/GGO/1.%20Beschrijving%20systeem%20en%20inzet%20op%20hoofdlijnen.html) en [technische beschrijving](https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html).

## Examples

### Fictief GGO-alert-resultaat
Fictief voorbeeld voor validatie en documentatie; vervang waarden en methode door projectspecifieke GGO-resultaten.
#### json
```json
{
  "indicator": "nl.provincie-utrecht.ggo.alert.geluid-stiltegebieden",
  "resultType": "alert",
  "theme": "geluid",
  "healthFunction": "bescherming",
  "projectAreaId": "voorbeeld-plangebied",
  "areaType": "buiten-centrum",
  "scenario": "voorbeeldvariant",
  "active": true,
  "evaluatedAt": "2026-12-02T14:17:08Z",
  "alertRule": "Fictieve ruimtelijke overlaptest; vervang door de vastgestelde GGO-alertregel.",
  "message": "Voorbeeldalert: beoordeel de gevolgen voor het relevante beschermde gebied."
}

```

#### jsonld
```jsonld
{
  "@context": "https://raw.githubusercontent.com/NielsHoffmann/ggo-register/master/build/annotated/provincie-utrecht/ggo/core/alert-result/context.jsonld",
  "indicator": "nl.provincie-utrecht.ggo.alert.geluid-stiltegebieden",
  "resultType": "alert",
  "theme": "geluid",
  "healthFunction": "bescherming",
  "projectAreaId": "voorbeeld-plangebied",
  "areaType": "buiten-centrum",
  "scenario": "voorbeeldvariant",
  "active": true,
  "evaluatedAt": "2026-12-02T14:17:08Z",
  "alertRule": "Fictieve ruimtelijke overlaptest; vervang door de vastgestelde GGO-alertregel.",
  "message": "Voorbeeldalert: beoordeel de gevolgen voor het relevante beschermde gebied."
}
```

#### ttl
```ttl
@prefix ns1: <https://data.provincie-utrecht.nl/def/ggo#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

[] ns1:active true ;
    ns1:alertRule "Fictieve ruimtelijke overlaptest; vervang door de vastgestelde GGO-alertregel." ;
    ns1:areaType "buiten-centrum" ;
    ns1:evaluatedAt "2026-12-02T14:17:08Z" ;
    ns1:healthFunction "bescherming" ;
    ns1:indicator "nl.provincie-utrecht.ggo.alert.geluid-stiltegebieden" ;
    ns1:message "Voorbeeldalert: beoordeel de gevolgen voor het relevante beschermde gebied." ;
    ns1:projectAreaId "voorbeeld-plangebied" ;
    ns1:resultType "alert" ;
    ns1:scenario "voorbeeldvariant" ;
    ns1:theme "geluid" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: GGO-alert-resultaat
description: "Resultaat van \xE9\xE9n GGO-alert-indicator voor \xE9\xE9n plangebied."
type: object
additionalProperties: false
required:
- indicator
- resultType
- theme
- healthFunction
- projectAreaId
- areaType
- active
- evaluatedAt
- alertRule
- message
properties:
  indicator:
    type: string
    minLength: 1
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#indicator
  resultType:
    const: alert
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#resultType
  theme:
    type: string
    minLength: 1
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#theme
  healthFunction:
    enum:
    - bescherming
    - bevordering
    - omgevingsverordening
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
  active:
    type: boolean
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#active
  evaluatedAt:
    type: string
    format: date-time
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#evaluatedAt
  alertRule:
    type: string
    minLength: 1
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#alertRule
  message:
    type: string
    minLength: 1
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#message
  intersections:
    type: array
    items:
      type: object
      additionalProperties: false
      required:
      - layer
      properties:
        layer:
          type: string
        featureId:
          type: string
        featureName:
          type: string
        overlapAreaM2:
          type: number
          minimum: 0
        overlapPercentage:
          type: number
          minimum: 0
          maximum: 100
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#intersections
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
  itemIdentifier: nl.provincie-utrecht.ggo.core.alert-result
  register: https://raw.githubusercontent.com/NielsHoffmann/ggo-register/master/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-04'

```

Links to the schema:

* YAML version: [schema.yaml](https://raw.githubusercontent.com/NielsHoffmann/ggo-register/master/build/annotated/provincie-utrecht/ggo/core/alert-result/schema.json)
* JSON version: [schema.json](https://raw.githubusercontent.com/NielsHoffmann/ggo-register/master/build/annotated/provincie-utrecht/ggo/core/alert-result/schema.yaml)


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
    "active": "https://data.provincie-utrecht.nl/def/ggo#active",
    "evaluatedAt": "https://data.provincie-utrecht.nl/def/ggo#evaluatedAt",
    "alertRule": "https://data.provincie-utrecht.nl/def/ggo#alertRule",
    "message": "https://data.provincie-utrecht.nl/def/ggo#message",
    "intersections": "https://data.provincie-utrecht.nl/def/ggo#intersections",
    "sourceData": "https://data.provincie-utrecht.nl/def/ggo#sourceData",
    "remarks": "https://data.provincie-utrecht.nl/def/ggo#remarks",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://raw.githubusercontent.com/NielsHoffmann/ggo-register/master/build/annotated/provincie-utrecht/ggo/core/alert-result/context.jsonld)


# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/NielsHoffmann/ggo-register](https://github.com/NielsHoffmann/ggo-register)
* Path: `_sources/core/alert-result`

