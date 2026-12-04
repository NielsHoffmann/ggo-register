# SensorThings PM10-observaties naar GGO-deelscores

Het blok profileert `geonovum-labs.ggo.core.sta-observation-set`. De transformatie `sta-observations-to-partial-scores` leest `result`, `phenomenonTime`, `resultTime`, de uitgewerkte `Datastream.ObservedProperty`, `Datastream.unitOfMeasurement` en de SensorThings-navigatielinks. De uitvoer voldoet aan `geonovum-labs.ggo.core.classified-observation-set`.

De klassegrenzen in `classification.yaml` blijven `under-development` tot inhoudelijke vaststelling.
