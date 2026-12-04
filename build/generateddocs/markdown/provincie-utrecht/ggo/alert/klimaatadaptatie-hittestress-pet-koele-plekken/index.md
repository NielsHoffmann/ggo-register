
# Klimaatadaptatie – hittestress (PET en koele plekken) (Schema)

`nl.provincie-utrecht.ggo.alert.klimaatadaptatie-hittestress-pet-koele-plekken` *v0.1*

GGO-alert voor PET-hittestress en koele plekken.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# Klimaatadaptatie – hittestress (PET en koele plekken)

**Type:** alert-indicator  
**Thema:** klimaatadaptatie  
**Functie:** bescherming

Signaleert relevante hittestress volgens PET en/of een tekort aan of aantasting van koele plekken.

Dit blok profileert `nl.provincie-utrecht.ggo.core.alert-result` en fixeert `indicator`, `resultType`, `theme` en `healthFunction`. De concrete activeringsregel, juridische grondslag en bronlaag moeten per implementatie en versie worden vastgesteld.

Bronnen: [GGO-methodiek](https://geo.provincie-utrecht.nl/publiek/GGO/1.%20Beschrijving%20systeem%20en%20inzet%20op%20hoofdlijnen.html) en [technische beschrijving](https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html).

## Examples

### Fictief resultaat: Klimaatadaptatie – hittestress (PET en koele plekken)
Fictief voorbeeld voor validatie en documentatie; vervang waarden en methode door projectspecifieke GGO-resultaten.
#### json
```json
{
  "indicator": "nl.provincie-utrecht.ggo.alert.klimaatadaptatie-hittestress-pet-koele-plekken",
  "resultType": "alert",
  "theme": "klimaatadaptatie",
  "healthFunction": "bescherming",
  "projectAreaId": "voorbeeld-plangebied",
  "areaType": "buiten-centrum",
  "scenario": "voorbeeldvariant",
  "active": true,
  "evaluatedAt": "2026-12-02T14:17:08Z",
  "alertRule": "Fictieve regel voor Klimaatadaptatie – hittestress (PET en koele plekken); vervang door de vastgestelde GGO-alertregel.",
  "message": "Voorbeeldalert voor Klimaatadaptatie – hittestress (PET en koele plekken): voer een inhoudelijke en, waar relevant, juridische beoordeling uit."
}

```

#### jsonld
```jsonld
{
  "@context": "https://raw.githubusercontent.com/NielsHoffmann/ggo-register/master/build/annotated/provincie-utrecht/ggo/alert/klimaatadaptatie-hittestress-pet-koele-plekken/context.jsonld",
  "indicator": "nl.provincie-utrecht.ggo.alert.klimaatadaptatie-hittestress-pet-koele-plekken",
  "resultType": "alert",
  "theme": "klimaatadaptatie",
  "healthFunction": "bescherming",
  "projectAreaId": "voorbeeld-plangebied",
  "areaType": "buiten-centrum",
  "scenario": "voorbeeldvariant",
  "active": true,
  "evaluatedAt": "2026-12-02T14:17:08Z",
  "alertRule": "Fictieve regel voor Klimaatadaptatie \u2013 hittestress (PET en koele plekken); vervang door de vastgestelde GGO-alertregel.",
  "message": "Voorbeeldalert voor Klimaatadaptatie \u2013 hittestress (PET en koele plekken): voer een inhoudelijke en, waar relevant, juridische beoordeling uit."
}
```

#### ttl
```ttl
@prefix ns1: <https://data.provincie-utrecht.nl/def/ggo#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

[] ns1:active true ;
    ns1:alertRule "Fictieve regel voor Klimaatadaptatie – hittestress (PET en koele plekken); vervang door de vastgestelde GGO-alertregel." ;
    ns1:areaType "buiten-centrum" ;
    ns1:evaluatedAt "2026-12-02T14:17:08Z" ;
    ns1:healthFunction "bescherming" ;
    ns1:indicator "nl.provincie-utrecht.ggo.alert.klimaatadaptatie-hittestress-pet-koele-plekken" ;
    ns1:message "Voorbeeldalert voor Klimaatadaptatie – hittestress (PET en koele plekken): voer een inhoudelijke en, waar relevant, juridische beoordeling uit." ;
    ns1:projectAreaId "voorbeeld-plangebied" ;
    ns1:resultType "alert" ;
    ns1:scenario "voorbeeldvariant" ;
    ns1:theme "klimaatadaptatie" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: "Klimaatadaptatie \u2013 hittestress (PET en koele plekken)"
description: Signaleert relevante hittestress volgens PET en/of een tekort aan of
  aantasting van koele plekken.
allOf:
- $ref: https://raw.githubusercontent.com/NielsHoffmann/ggo-register/master/build/annotated/provincie-utrecht/ggo/core/alert-result/schema.yaml
- type: object
  properties:
    indicator:
      const: nl.provincie-utrecht.ggo.alert.klimaatadaptatie-hittestress-pet-koele-plekken
    resultType:
      const: alert
    theme:
      const: klimaatadaptatie
    healthFunction:
      const: bescherming
x-bblocks-metadata:
  itemIdentifier: nl.provincie-utrecht.ggo.alert.klimaatadaptatie-hittestress-pet-koele-plekken
  register: https://raw.githubusercontent.com/NielsHoffmann/ggo-register/master/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-04'

```

Links to the schema:

* YAML version: [schema.yaml](https://raw.githubusercontent.com/NielsHoffmann/ggo-register/master/build/annotated/provincie-utrecht/ggo/alert/klimaatadaptatie-hittestress-pet-koele-plekken/schema.json)
* JSON version: [schema.json](https://raw.githubusercontent.com/NielsHoffmann/ggo-register/master/build/annotated/provincie-utrecht/ggo/alert/klimaatadaptatie-hittestress-pet-koele-plekken/schema.yaml)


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
[context.jsonld](https://raw.githubusercontent.com/NielsHoffmann/ggo-register/master/build/annotated/provincie-utrecht/ggo/alert/klimaatadaptatie-hittestress-pet-koele-plekken/context.jsonld)


# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/NielsHoffmann/ggo-register](https://github.com/NielsHoffmann/ggo-register)
* Path: `_sources/alert/klimaatadaptatie-hittestress-pet-koele-plekken`

