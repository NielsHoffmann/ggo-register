
# Externe veiligheid – risico- en aandachtsgebieden (Schema)

`nl.provincie-utrecht.ggo.alert.externe-veiligheid-risico-en-aandachtsgebieden` *v0.1*

GGO-alert voor risico- en aandachtsgebieden.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# Externe veiligheid – risico- en aandachtsgebieden

**Type:** alert-indicator  
**Thema:** externe-veiligheid  
**Functie:** bescherming

Signaleert overlap van het plangebied met externe-veiligheidsrisicogebieden of aandachtsgebieden.

Dit blok profileert `nl.provincie-utrecht.ggo.core.alert-result` en fixeert `indicator`, `resultType`, `theme` en `healthFunction`. De concrete activeringsregel, juridische grondslag en bronlaag moeten per implementatie en versie worden vastgesteld.

Bronnen: [GGO-methodiek](https://geo.provincie-utrecht.nl/publiek/GGO/1.%20Beschrijving%20systeem%20en%20inzet%20op%20hoofdlijnen.html) en [technische beschrijving](https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html).

## Examples

### Fictief resultaat: Externe veiligheid – risico- en aandachtsgebieden
Fictief voorbeeld voor validatie en documentatie; vervang waarden en methode door projectspecifieke GGO-resultaten.
#### json
```json
{
  "indicator": "nl.provincie-utrecht.ggo.alert.externe-veiligheid-risico-en-aandachtsgebieden",
  "resultType": "alert",
  "theme": "externe-veiligheid",
  "healthFunction": "bescherming",
  "projectAreaId": "voorbeeld-plangebied",
  "areaType": "buiten-centrum",
  "scenario": "voorbeeldvariant",
  "active": true,
  "evaluatedAt": "2026-12-02T14:17:08Z",
  "alertRule": "Fictieve regel voor Externe veiligheid – risico- en aandachtsgebieden; vervang door de vastgestelde GGO-alertregel.",
  "message": "Voorbeeldalert voor Externe veiligheid – risico- en aandachtsgebieden: voer een inhoudelijke en, waar relevant, juridische beoordeling uit."
}

```

#### jsonld
```jsonld
{
  "@context": "https://raw.githubusercontent.com/NielsHoffmann/ggo-register/master/build/annotated/provincie-utrecht/ggo/alert/externe-veiligheid-risico-en-aandachtsgebieden/context.jsonld",
  "indicator": "nl.provincie-utrecht.ggo.alert.externe-veiligheid-risico-en-aandachtsgebieden",
  "resultType": "alert",
  "theme": "externe-veiligheid",
  "healthFunction": "bescherming",
  "projectAreaId": "voorbeeld-plangebied",
  "areaType": "buiten-centrum",
  "scenario": "voorbeeldvariant",
  "active": true,
  "evaluatedAt": "2026-12-02T14:17:08Z",
  "alertRule": "Fictieve regel voor Externe veiligheid \u2013 risico- en aandachtsgebieden; vervang door de vastgestelde GGO-alertregel.",
  "message": "Voorbeeldalert voor Externe veiligheid \u2013 risico- en aandachtsgebieden: voer een inhoudelijke en, waar relevant, juridische beoordeling uit."
}
```

#### ttl
```ttl
@prefix ns1: <https://data.provincie-utrecht.nl/def/ggo#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

[] ns1:active true ;
    ns1:alertRule "Fictieve regel voor Externe veiligheid – risico- en aandachtsgebieden; vervang door de vastgestelde GGO-alertregel." ;
    ns1:areaType "buiten-centrum" ;
    ns1:evaluatedAt "2026-12-02T14:17:08Z" ;
    ns1:healthFunction "bescherming" ;
    ns1:indicator "nl.provincie-utrecht.ggo.alert.externe-veiligheid-risico-en-aandachtsgebieden" ;
    ns1:message "Voorbeeldalert voor Externe veiligheid – risico- en aandachtsgebieden: voer een inhoudelijke en, waar relevant, juridische beoordeling uit." ;
    ns1:projectAreaId "voorbeeld-plangebied" ;
    ns1:resultType "alert" ;
    ns1:scenario "voorbeeldvariant" ;
    ns1:theme "externe-veiligheid" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: "Externe veiligheid \u2013 risico- en aandachtsgebieden"
description: Signaleert overlap van het plangebied met externe-veiligheidsrisicogebieden
  of aandachtsgebieden.
allOf:
- $ref: https://raw.githubusercontent.com/NielsHoffmann/ggo-register/master/build/annotated/provincie-utrecht/ggo/core/alert-result/schema.yaml
- type: object
  properties:
    indicator:
      const: nl.provincie-utrecht.ggo.alert.externe-veiligheid-risico-en-aandachtsgebieden
    resultType:
      const: alert
    theme:
      const: externe-veiligheid
    healthFunction:
      const: bescherming
x-bblocks-metadata:
  itemIdentifier: nl.provincie-utrecht.ggo.alert.externe-veiligheid-risico-en-aandachtsgebieden
  register: https://raw.githubusercontent.com/NielsHoffmann/ggo-register/master/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-04'

```

Links to the schema:

* YAML version: [schema.yaml](https://raw.githubusercontent.com/NielsHoffmann/ggo-register/master/build/annotated/provincie-utrecht/ggo/alert/externe-veiligheid-risico-en-aandachtsgebieden/schema.json)
* JSON version: [schema.json](https://raw.githubusercontent.com/NielsHoffmann/ggo-register/master/build/annotated/provincie-utrecht/ggo/alert/externe-veiligheid-risico-en-aandachtsgebieden/schema.yaml)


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
[context.jsonld](https://raw.githubusercontent.com/NielsHoffmann/ggo-register/master/build/annotated/provincie-utrecht/ggo/alert/externe-veiligheid-risico-en-aandachtsgebieden/context.jsonld)


# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/NielsHoffmann/ggo-register](https://github.com/NielsHoffmann/ggo-register)
* Path: `_sources/alert/externe-veiligheid-risico-en-aandachtsgebieden`

