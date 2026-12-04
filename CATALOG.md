# Catalogus

## Kernblokken

| Identifier | Naam |
|---|---|
| `geonovum-labs.ggo.core.score-result` | GGO-score-resultaat |
| `geonovum-labs.ggo.core.alert-result` | GGO-alert-resultaat |
| `geonovum-labs.ggo.core.sta-observation` | GGO-profiel van `ogc.api.sta.Observation` |
| `geonovum-labs.ggo.core.sta-observation-set` | GGO-context rond SensorThings Observations |
| `geonovum-labs.ggo.core.raw-observation-set` | Compatibiliteitsalias voor de SensorThings-observatieset |
| `geonovum-labs.ggo.core.classified-observation-set` | GGO-set van geclassificeerde SensorThings Observations |

## Classificatieblokken luchtkwaliteit (2)

| Identifier | Invoer | Uitvoer |
|---|---|---|
| `geonovum-labs.ggo.classification.luchtkwaliteit-no2` | SensorThings NO₂ Observation-set | Klasse en deelscore met STA-herkomst |
| `geonovum-labs.ggo.classification.luchtkwaliteit-pm10` | SensorThings PM10 Observation-set | Klasse en deelscore met STA-herkomst |

## Score-indicatoren en aggregatietransformaties (16)

| Scoreprofiel | Transformatie | Naam |
|---|---|---|
| `geonovum-labs.ggo.score.geluid-industrie` | `geonovum-labs.ggo.transform.geluid-industrie` | Geluid – industrie |
| `geonovum-labs.ggo.score.geluid-wegverkeer` | `geonovum-labs.ggo.transform.geluid-wegverkeer` | Geluid – wegverkeer |
| `geonovum-labs.ggo.score.geluid-spoorwegverkeer` | `geonovum-labs.ggo.transform.geluid-spoorwegverkeer` | Geluid – spoorwegverkeer |
| `geonovum-labs.ggo.score.geluid-luchtvaart` | `geonovum-labs.ggo.transform.geluid-luchtvaart` | Geluid – luchtvaart |
| `geonovum-labs.ggo.score.geluid-windturbines` | `geonovum-labs.ggo.transform.geluid-windturbines` | Geluid – windturbines |
| `geonovum-labs.ggo.score.luchtkwaliteit-no2` | `geonovum-labs.ggo.transform.luchtkwaliteit-no2` | Luchtkwaliteit – NO₂ |
| `geonovum-labs.ggo.score.luchtkwaliteit-pm10` | `geonovum-labs.ggo.transform.luchtkwaliteit-pm10` | Luchtkwaliteit – PM10 |
| `geonovum-labs.ggo.score.luchtkwaliteit-pm25` | `geonovum-labs.ggo.transform.luchtkwaliteit-pm25` | Luchtkwaliteit – PM2,5 |
| `geonovum-labs.ggo.score.geur-bedrijven` | `geonovum-labs.ggo.transform.geur-bedrijven` | Geurhinder – bedrijven |
| `geonovum-labs.ggo.score.geur-veehouderijen` | `geonovum-labs.ggo.transform.geur-veehouderijen` | Geurhinder – veehouderijen |
| `geonovum-labs.ggo.score.geur-biovergisting` | `geonovum-labs.ggo.transform.geur-biovergisting` | Geurhinder – biovergisting |
| `geonovum-labs.ggo.score.externe-veiligheid-plaatsgebonden-risico` | `geonovum-labs.ggo.transform.externe-veiligheid-plaatsgebonden-risico` | Externe veiligheid – plaatsgebonden risico |
| `geonovum-labs.ggo.score.klimaatadaptatie-hittestress` | `geonovum-labs.ggo.transform.klimaatadaptatie-hittestress` | Klimaatadaptatie – hittestress |
| `geonovum-labs.ggo.score.groen-openbaar-groen` | `geonovum-labs.ggo.transform.groen-openbaar-groen` | Groen en gezondheid – openbaar groen |
| `geonovum-labs.ggo.score.bewegen-beweegvriendelijkheid` | `geonovum-labs.ggo.transform.bewegen-beweegvriendelijkheid` | Bewegen – beweegvriendelijkheid |
| `geonovum-labs.ggo.score.bewegen-actief-verkeer` | `geonovum-labs.ggo.transform.bewegen-actief-verkeer` | Bewegen – actief verkeer |

## Alert-indicatoren (13)

| Identifier | Naam |
|---|---|
| `geonovum-labs.ggo.alert.straling-hoogspanningslijnen` | Straling – hoogspanningslijnen |
| `geonovum-labs.ggo.alert.geluid-stiltegebieden` | Geluid – stiltegebieden |
| `geonovum-labs.ggo.alert.externe-veiligheid-risico-en-aandachtsgebieden` | Externe veiligheid – risico- en aandachtsgebieden |
| `geonovum-labs.ggo.alert.klimaatadaptatie-hittestress-pet-koele-plekken` | Klimaatadaptatie – hittestress (PET en koele plekken) |
| `geonovum-labs.ggo.alert.klimaatadaptatie-waterveiligheid` | Klimaatadaptatie – waterveiligheid |
| `geonovum-labs.ggo.alert.groen-openbaar-groen` | Groen en gezondheid – openbaar groen |
| `geonovum-labs.ggo.alert.woningbouw-grens-stedelijk-gebied` | Woningbouw – grens stedelijk gebied |
| `geonovum-labs.ggo.alert.woningbouw-bouwen-buiten-stedelijk-gebied` | Woningbouw – bouwen buiten stedelijk gebied |
| `geonovum-labs.ggo.alert.erfgoed-werelderfgoed` | Erfgoed – werelderfgoed |
| `geonovum-labs.ggo.alert.erfgoed-cultureel-erfgoed` | Erfgoed – cultureel erfgoed |
| `geonovum-labs.ggo.alert.recreatie-recreatiegebieden` | Recreatie – recreatiegebieden |
| `geonovum-labs.ggo.alert.ecologie-natuurgebieden` | Ecologie – natuurgebieden |
| `geonovum-labs.ggo.alert.drinkwater-bescherming-winning` | Drinkwater – bescherming drinkwaterwinning |

