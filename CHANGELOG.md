# Wijzigingen

## 0.4 — 2026-12-04

- `ogc.api.sta.Observation` geïmporteerd en geprofileerd voor GGO.
- Nieuwe blokken `core.sta-observation` en `core.sta-observation-set`.
- NO₂- en PM10-classificaties lezen SensorThings `result`, Datastream, ObservedProperty en unitOfMeasurement.
- SensorThings-identificatie, tijd en navigatielinks blijven behouden tot in het score-resultaat.
- `core.raw-observation-set` blijft als compatibiliteitsalias, maar verwijst nu naar de STA-set.
- JSON-FG-eindvoorbeelden en ketenvalidatie toegevoegd.
- Register: 53 Building Blocks en 19 uitvoerbare transformaties.

## 0.3 - 2026-12-04

- Nieuw kernblok `geonovum-labs.ggo.core.raw-observation-set`.
- Nieuwe classificatieblokken voor NO₂ en PM10.
- Omzetting van `value` + `unit` naar `class`, `classificationRule` en `partialScore`.
- Validator test de volledige classificatie- en aggregatieketens.
- Register: 51 Building Blocks en 19 uitvoerbare transformaties.

## 0.2 — 2026-12-04

- Registerprefix gewijzigd van de eerdere werkprefix naar `geonovum-labs.ggo.`.
- Alle `bblocks://`-verwijzingen, profielrelaties, voorbeelden en inventarissen naar de nieuwe prefix gemigreerd.
- Nieuw kernblok `geonovum-labs.ggo.core.classified-observation-set`.
- Het score-resultaat uitgebreid met `observationId`, `classificationRule` en `partialScore` voor herleidbare scorevorming.
- Zestien indicatorspecifieke transformatieblokken toegevoegd.
- Zeventien Python-transformaties toegevoegd en lokaal uitgevoerd in de validator.
- Voor wegverkeersgeluid de openbare Lden-classificatietabel machineleesbaar opgenomen, inclusief een rechtstreekse transformatie van ruwe Lden-observaties naar deelscores en eindscore.
- `transformaties.csv` toegevoegd als inventaris van invoerprofielen, uitvoerprofielen en transformaties.
- Validator uitgebreid met transformuitvoering, uitvoerschemavalidatie, prefixcontrole en herkomstcontrole.
