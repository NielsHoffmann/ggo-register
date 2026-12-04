# Observaties naar score – Externe veiligheid – plaatsgebonden risico

Dit blok profileert `geonovum-labs.ggo.core.classified-observation-set` voor `geonovum-labs.ggo.score.externe-veiligheid-plaatsgebonden-risico` en publiceert de Python-transformatie `observations-to-score`.

De invoer legt per observatie de keten vast:

`observationId` → `class` → `classificationRule` → `partialScore`.

De transformatie berekent de indicatorscore als `Σ(count × partialScore) / Σ(count)`, begrenst de uitkomst op 0–10 en leidt daaruit `qualityLevel` af. De volledige classificatie wordt in het uitvoerobject onder `observations` behouden. Daardoor is iedere bijdrage aan de eindscore controleerbaar.

De waarden in `example.json` zijn fictief. De classificatieregels verwijzen naar de [technische beschrijving](https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html).
