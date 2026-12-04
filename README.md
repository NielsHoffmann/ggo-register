# GGO-indicatoren — OGC Building Blocks-register

Release 0.4 gebruikt voor de observatielaag **OGC SensorThings API 1.1**. De individuele observatie is een profiel van `ogc.api.sta.Observation`; de bestaande GGO-score-uitvoer blijft bruikbaar als `properties` van het GGO JSON-FG-register.

## Inhoud

- **6 kernblokken**, inclusief `core.sta-observation` en `core.sta-observation-set`;
- **16 score-indicatorprofielen**;
- **13 alert-indicatorprofielen**;
- **2 uitvoerbare luchtkwaliteitsclassificatieblokken**;
- **16 aggregatieblokken**;
- de oude `core.raw-observation-set` als compatibiliteitsalias.

Totaal: **53 OGC Building Blocks** en **19 uitvoerbare transformaties**.

## Reproduceerbare keten

```text
ogc.api.sta.Observation
  -> geonovum-labs.ggo.core.sta-observation
  -> geonovum-labs.ggo.core.sta-observation-set
  -> geonovum-labs.ggo.classification.luchtkwaliteit-no2 | luchtkwaliteit-pm10
  -> geonovum-labs.ggo.core.classified-observation-set
  -> geonovum-labs.ggo.transform.luchtkwaliteit-no2 | luchtkwaliteit-pm10
  -> geonovum-labs.ggo.score.luchtkwaliteit-no2 | luchtkwaliteit-pm10
  -> geonovum-labs.ggo.features.score.luchtkwaliteit-no2 | luchtkwaliteit-pm10
```

De classificatie leest `result` uit de SensorThings Observation, de eenheid uit `Datastream.unitOfMeasurement`, de meetgrootheid uit `Datastream.ObservedProperty`, en bewaart `@iot.id`, `@iot.selfLink`, `phenomenonTime`, `resultTime`, Datastream- en FeatureOfInterest-links in het GGO-resultaat. `parameters["ggo:count"]` levert het aggregatiegewicht (standaard 1).

## JSON-FG-compatibiliteit

De verplichte structuur van `core.score-result` is niet gewijzigd. Alleen optionele SensorThings-herkomstvelden zijn toegevoegd. Onder `demo/air-quality-sensorthings-chain/` eindigt iedere keten in een JSON-FG Feature die hetzelfde score-resultaat onder `properties` bevat.

## Imports

`bblocks-config.yaml` importeert naast `default` het SensorThings-register op `https://ogcincubator.github.io/bblocks-sta/build/register.json`. De lokale fixture onder `vendor/bblocks-sta/` is uitsluitend voor offline validatie.

## Valideren

```bash
python validate.py
```

## Bronnen

- [OGC SensorThings API Part 1: Sensing 1.1](https://docs.ogc.org/is/18-088/18-088.html)
- [OGC SensorThings Building Blocks](https://github.com/ogcincubator/bblocks-sta)
- [GGO technische beschrijving](https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html)
- [OGC Building Blocks: schemahergebruik](https://ogcincubator.github.io/bblocks-docs/create/schema)
