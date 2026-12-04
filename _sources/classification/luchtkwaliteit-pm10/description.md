# Ruwe PM10-observatie naar deelscore

Dit blok accepteert `geonovum-labs.ggo.core.raw-observation-set` en levert `geonovum-labs.ggo.core.classified-observation-set`. De bestaande transform `geonovum-labs.ggo.transform.luchtkwaliteit-pm10` aggregeert de uitvoer naar een indicatorscore.

| Regel | Concentratie | Deelscore | Kwaliteitsniveau |
|---|---:|---:|---|
| `lt-15` | < 15 µg/m³ | 10 | optimum |
| `15-20` | 15 tot < 20 µg/m³ | 8 | basis |
| `20-40` | 20 tot < 40 µg/m³ | 6 | minimum |
| `gte-40` | ≥ 40 µg/m³ | 0 | onder-minimum |

Een invoer van **15.2 µg/m³** levert klasse **`15-20`** en deelscore **8**.

De grenzen staan in `classification.yaml`. Het blok is `under-development`; laat grenzen en regelidentificaties inhoudelijk vaststellen vóór productiegebruik.
