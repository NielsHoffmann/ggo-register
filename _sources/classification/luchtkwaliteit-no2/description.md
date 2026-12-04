# Ruwe NO₂-observatie naar deelscore

Dit blok accepteert `geonovum-labs.ggo.core.raw-observation-set` en levert `geonovum-labs.ggo.core.classified-observation-set`. De bestaande transform `geonovum-labs.ggo.transform.luchtkwaliteit-no2` aggregeert de uitvoer naar een indicatorscore.

| Regel | Concentratie | Deelscore | Kwaliteitsniveau |
|---|---:|---:|---|
| `lt-10` | < 10 µg/m³ | 10 | optimum |
| `10-20` | 10 tot < 20 µg/m³ | 8 | basis |
| `20-40` | 20 tot < 40 µg/m³ | 6 | minimum |
| `gte-40` | ≥ 40 µg/m³ | 0 | onder-minimum |

Een invoer van **18.5 µg/m³** levert klasse **`10-20`** en deelscore **8**.

De grenzen staan in `classification.yaml`. Het blok is `under-development`; laat grenzen en regelidentificaties inhoudelijk vaststellen vóór productiegebruik.
