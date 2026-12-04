# GGO-indicatoren Provincie Utrecht

OGC Blocks voor GGO-observaties als OGC SensorThings API Observations, classificaties, deelscores, scores en alerts.

Register voor de Utrechtse GGO-methodiek met SensorThings Observation-profielen, classificatie naar deelscores en aggregatie naar JSON-FG-compatibele indicatorscores.

## Building Blocks

### `geonovum-labs.ggo.core.alert-result` — GGO-alert-resultaat

**Type:** schema

Generiek gegevensmodel voor een GGO-alert die door ruimtelijke overlap of een andere indicatorregel wordt geactiveerd.

### `geonovum-labs.ggo.core.classified-observation-set` — GGO-set van geclassificeerde observaties

**Type:** schema

Invoer voor een GGO-scoretransformatie: observaties met klasse, toegepaste classificatieregel, deelscore en gewicht/aantal.

### `geonovum-labs.ggo.core.score-result` — GGO-score-resultaat

**Type:** schema

Generiek gegevensmodel voor een GGO-kwaliteitsscore van 0 tot en met 10 voor één indicator en één plangebied.

### `geonovum-labs.ggo.core.sta-observation` — GGO-profiel van SensorThings Observation

**Type:** schema

Profileert ogc.api.sta.Observation voor reproduceerbare GGO-classificatie met een numeriek resultaat, een uitgewerkte Datastream en bronlinks.

### `geonovum-labs.ggo.alert.drinkwater-bescherming-winning` — Drinkwater – bescherming drinkwaterwinning

**Type:** schema

Ruimtelijke GGO-alert voor bescherming van drinkwaterwinning.

### `geonovum-labs.ggo.alert.ecologie-natuurgebieden` — Ecologie – natuurgebieden

**Type:** schema

Ruimtelijke GGO-alert voor natuurgebieden.

### `geonovum-labs.ggo.alert.erfgoed-cultureel-erfgoed` — Erfgoed – cultureel erfgoed

**Type:** schema

Ruimtelijke GGO-alert voor cultureel erfgoed.

### `geonovum-labs.ggo.alert.erfgoed-werelderfgoed` — Erfgoed – werelderfgoed

**Type:** schema

Ruimtelijke GGO-alert voor werelderfgoed.

### `geonovum-labs.ggo.alert.externe-veiligheid-risico-en-aandachtsgebieden` — Externe veiligheid – risico- en aandachtsgebieden

**Type:** schema

GGO-alert voor risico- en aandachtsgebieden.

### `geonovum-labs.ggo.alert.geluid-stiltegebieden` — Geluid – stiltegebieden

**Type:** schema

GGO-alert voor stiltegebieden.

### `geonovum-labs.ggo.alert.groen-openbaar-groen` — Groen en gezondheid – openbaar groen

**Type:** schema

GGO-alert voor openbaar groen in het gebied.

### `geonovum-labs.ggo.alert.klimaatadaptatie-hittestress-pet-koele-plekken` — Klimaatadaptatie – hittestress (PET en koele plekken)

**Type:** schema

GGO-alert voor PET-hittestress en koele plekken.

### `geonovum-labs.ggo.alert.klimaatadaptatie-waterveiligheid` — Klimaatadaptatie – waterveiligheid

**Type:** schema

GGO-alert voor waterveiligheid.

### `geonovum-labs.ggo.alert.recreatie-recreatiegebieden` — Recreatie – recreatiegebieden

**Type:** schema

Ruimtelijke GGO-alert voor recreatiegebieden.

### `geonovum-labs.ggo.alert.straling-hoogspanningslijnen` — Straling – hoogspanningslijnen

**Type:** schema

GGO-alert voor elektromagnetische straling bij hoogspanningslijnen.

### `geonovum-labs.ggo.alert.woningbouw-bouwen-buiten-stedelijk-gebied` — Woningbouw – bouwen buiten stedelijk gebied

**Type:** schema

Ruimtelijke GGO-alert voor bouwen buiten stedelijk gebied.

### `geonovum-labs.ggo.alert.woningbouw-grens-stedelijk-gebied` — Woningbouw – grens stedelijk gebied

**Type:** schema

Ruimtelijke GGO-alert voor de grens van stedelijk gebied.

### `geonovum-labs.ggo.transform.bewegen-actief-verkeer` — Observaties naar score – Bewegen – actief verkeer

**Type:** schema

Uitvoerbare, herleidbare transformatie van geclassificeerde observaties naar de GGO-score voor Bewegen – actief verkeer.

### `geonovum-labs.ggo.transform.bewegen-beweegvriendelijkheid` — Observaties naar score – Bewegen – beweegvriendelijkheid

**Type:** schema

Uitvoerbare, herleidbare transformatie van geclassificeerde observaties naar de GGO-score voor Bewegen – beweegvriendelijkheid.

### `geonovum-labs.ggo.transform.externe-veiligheid-plaatsgebonden-risico` — Observaties naar score – Externe veiligheid – plaatsgebonden risico

**Type:** schema

Uitvoerbare, herleidbare transformatie van geclassificeerde observaties naar de GGO-score voor Externe veiligheid – plaatsgebonden risico.

### `geonovum-labs.ggo.transform.geluid-industrie` — Observaties naar score – Geluid – industrie

**Type:** schema

Uitvoerbare, herleidbare transformatie van geclassificeerde observaties naar de GGO-score voor Geluid – industrie.

### `geonovum-labs.ggo.transform.geluid-luchtvaart` — Observaties naar score – Geluid – luchtvaart

**Type:** schema

Uitvoerbare, herleidbare transformatie van geclassificeerde observaties naar de GGO-score voor Geluid – luchtvaart.

### `geonovum-labs.ggo.transform.geluid-spoorwegverkeer` — Observaties naar score – Geluid – spoorwegverkeer

**Type:** schema

Uitvoerbare, herleidbare transformatie van geclassificeerde observaties naar de GGO-score voor Geluid – spoorwegverkeer.

### `geonovum-labs.ggo.transform.geluid-wegverkeer` — Observaties naar score – Geluid – wegverkeer

**Type:** schema

Uitvoerbare, herleidbare transformatie van geclassificeerde observaties naar de GGO-score voor Geluid – wegverkeer.

### `geonovum-labs.ggo.transform.geluid-windturbines` — Observaties naar score – Geluid – windturbines

**Type:** schema

Uitvoerbare, herleidbare transformatie van geclassificeerde observaties naar de GGO-score voor Geluid – windturbines.

### `geonovum-labs.ggo.transform.geur-bedrijven` — Observaties naar score – Geurhinder – bedrijven

**Type:** schema

Uitvoerbare, herleidbare transformatie van geclassificeerde observaties naar de GGO-score voor Geurhinder – bedrijven.

### `geonovum-labs.ggo.transform.geur-biovergisting` — Observaties naar score – Geurhinder – biovergisting

**Type:** schema

Uitvoerbare, herleidbare transformatie van geclassificeerde observaties naar de GGO-score voor Geurhinder – biovergisting.

### `geonovum-labs.ggo.transform.geur-veehouderijen` — Observaties naar score – Geurhinder – veehouderijen

**Type:** schema

Uitvoerbare, herleidbare transformatie van geclassificeerde observaties naar de GGO-score voor Geurhinder – veehouderijen.

### `geonovum-labs.ggo.transform.groen-openbaar-groen` — Observaties naar score – Groen en gezondheid – openbaar groen

**Type:** schema

Uitvoerbare, herleidbare transformatie van geclassificeerde observaties naar de GGO-score voor Groen en gezondheid – openbaar groen.

### `geonovum-labs.ggo.transform.klimaatadaptatie-hittestress` — Observaties naar score – Klimaatadaptatie – hittestress

**Type:** schema

Uitvoerbare, herleidbare transformatie van geclassificeerde observaties naar de GGO-score voor Klimaatadaptatie – hittestress.

### `geonovum-labs.ggo.transform.luchtkwaliteit-no2` — Observaties naar score – Luchtkwaliteit – NO₂

**Type:** schema

Uitvoerbare, herleidbare transformatie van geclassificeerde observaties naar de GGO-score voor Luchtkwaliteit – NO₂.

### `geonovum-labs.ggo.transform.luchtkwaliteit-pm10` — Observaties naar score – Luchtkwaliteit – PM10

**Type:** schema

Uitvoerbare, herleidbare transformatie van geclassificeerde observaties naar de GGO-score voor Luchtkwaliteit – PM10.

### `geonovum-labs.ggo.transform.luchtkwaliteit-pm25` — Observaties naar score – Luchtkwaliteit – PM2,5

**Type:** schema

Uitvoerbare, herleidbare transformatie van geclassificeerde observaties naar de GGO-score voor Luchtkwaliteit – PM2,5.

### `geonovum-labs.ggo.score.bewegen-actief-verkeer` — Bewegen – actief verkeer

**Type:** schema

GGO-score voor actief verkeer.

### `geonovum-labs.ggo.score.bewegen-beweegvriendelijkheid` — Bewegen – beweegvriendelijkheid

**Type:** schema

GGO-score voor beweegvriendelijkheid.

### `geonovum-labs.ggo.score.externe-veiligheid-plaatsgebonden-risico` — Externe veiligheid – plaatsgebonden risico

**Type:** schema

GGO-score voor plaatsgebonden risico.

### `geonovum-labs.ggo.score.geluid-industrie` — Geluid – industrie

**Type:** schema

GGO-score voor geluidbelasting door industrie.

### `geonovum-labs.ggo.score.geluid-luchtvaart` — Geluid – luchtvaart

**Type:** schema

GGO-score voor geluidbelasting door luchtvaart.

### `geonovum-labs.ggo.score.geluid-spoorwegverkeer` — Geluid – spoorwegverkeer

**Type:** schema

GGO-score voor geluidbelasting door spoorwegverkeer.

### `geonovum-labs.ggo.score.geluid-wegverkeer` — Geluid – wegverkeer

**Type:** schema

GGO-score voor geluidbelasting door wegverkeer.

### `geonovum-labs.ggo.score.geluid-windturbines` — Geluid – windturbines

**Type:** schema

GGO-score voor geluidbelasting door windturbines.

### `geonovum-labs.ggo.score.geur-bedrijven` — Geurhinder – bedrijven

**Type:** schema

GGO-score voor geurhinder door bedrijven.

### `geonovum-labs.ggo.score.geur-biovergisting` — Geurhinder – biovergisting

**Type:** schema

GGO-score voor geurhinder door biovergisting.

### `geonovum-labs.ggo.score.geur-veehouderijen` — Geurhinder – veehouderijen

**Type:** schema

GGO-score voor geurhinder door veehouderijen.

### `geonovum-labs.ggo.score.groen-openbaar-groen` — Groen en gezondheid – openbaar groen

**Type:** schema

GGO-score voor openbaar groen in het gebied.

### `geonovum-labs.ggo.score.klimaatadaptatie-hittestress` — Klimaatadaptatie – hittestress

**Type:** schema

GGO-score voor hittestress.

### `geonovum-labs.ggo.score.luchtkwaliteit-no2` — Luchtkwaliteit – NO₂

**Type:** schema

GGO-score voor stikstofdioxide (NO₂).

### `geonovum-labs.ggo.score.luchtkwaliteit-pm10` — Luchtkwaliteit – PM10

**Type:** schema

GGO-score voor fijnstof PM10.

### `geonovum-labs.ggo.score.luchtkwaliteit-pm25` — Luchtkwaliteit – PM2,5

**Type:** schema

GGO-score voor fijnstof PM2,5.

### `geonovum-labs.ggo.core.sta-observation-set` — GGO-set van SensorThings Observations

**Type:** schema

Verbindt GGO-berekeningscontext met één of meer ogc.api.sta.Observation-profielen.

### `geonovum-labs.ggo.classification.luchtkwaliteit-no2` — Ruwe NO₂-observatie naar deelscore

**Type:** schema

Uitvoerbare transformatie van SensorThings jaargemiddelde NO₂ observaties in µg/m³ naar een GGO-klasse en deelscore.

### `geonovum-labs.ggo.classification.luchtkwaliteit-pm10` — Ruwe PM10-observatie naar deelscore

**Type:** schema

Uitvoerbare transformatie van SensorThings jaargemiddelde PM10 observaties in µg/m³ naar een GGO-klasse en deelscore.

### `geonovum-labs.ggo.core.raw-observation-set` — GGO-set van ruwe observaties (compatibiliteitsalias)

**Type:** schema

Compatibiliteitsidentifier voor de SensorThings-gebaseerde observatieset; nieuwe implementaties gebruiken core.sta-observation-set.

