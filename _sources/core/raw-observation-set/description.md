# GGO-set van ruwe observaties

Dit kernblok beschrijft de invoer vóór classificatie. Per observatie zijn alleen `value` en `unit` verplicht. De indicatorspecifieke classificatieblokken vullen een ontbrekende `observationId`, `metric` en `count` deterministisch aan en voegen `class`, `classificationRule` en `partialScore` toe.

De uitvoer voldoet aan `geonovum-labs.ggo.core.classified-observation-set` en kan rechtstreeks naar het aggregatieblok voor dezelfde indicator.
