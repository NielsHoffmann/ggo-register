# GGO-score-resultaat

Generiek resultaatmodel voor één GGO-indicator met een score van **0 tot en met 10**. De methodiek onderscheidt minimale kwaliteit (6), basiskwaliteit (8) en optimale kwaliteit (10). Scores worden per indicator vastgesteld; dit blok bevat bewust geen totaalscore.

De eigenschap `observations` bewaart nu de volledige herleidingsketen van iedere bijdrage aan de score: `observationId`, de waargenomen `class`, de toegepaste `classificationRule`, `partialScore` en `count`. De blokken onder `transform/` zetten een `geonovum-labs.ggo.core.classified-observation-set` om in dit resultaatmodel.

Bronnen: [GGO-methodiek](https://geo.provincie-utrecht.nl/publiek/GGO/1.%20Beschrijving%20systeem%20en%20inzet%20op%20hoofdlijnen.html) en [technische beschrijving](https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html).
