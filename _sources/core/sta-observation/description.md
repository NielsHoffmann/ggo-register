# GGO-profiel van SensorThings Observation

Dit blok profileert het geïmporteerde `ogc.api.sta.Observation`-blok. De GGO-classificatie gebruikt `result` als meetwaarde, `phenomenonTime` en `resultTime` als tijdsherkomst, de uitgewerkte `Datastream.ObservedProperty` als meetgrootheid en `Datastream.unitOfMeasurement` als eenheid. `parameters["ggo:count"]` is een optioneel gewicht/aantal; standaard is dit 1.

De navigatielinks en `@iot.selfLink` blijven behouden zodat elk GGO-resultaat naar de oorspronkelijke SensorThings-entiteiten kan worden herleid.
