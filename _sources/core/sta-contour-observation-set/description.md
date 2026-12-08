# SensorThings contour observations

Elke contour is een `ogc.api.sta.Observation`-profiel:

- `result` bevat de concentratie of geluidbelasting;
- `Datastream.ObservedProperty` identificeert de indicator;
- `Datastream.unitOfMeasurement` levert de eenheid;
- `FeatureOfInterest.feature` bevat de contourgeometrie.

De geometrieën en woningpunten moeten in hetzelfde CRS zijn aangeleverd. Het profiel gebruikt de SensorThings-identificatie en herkomstvelden ongewijzigd.
