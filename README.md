# GGO OGC Building Block Register v0.5.0 – woningblootstelling

Deze versie modelleert de GGO-systematiek als een expliciete ruimtelijke en rekenkundige keten:

```text
ogc.api.sta.Observation met contourgeometrie
→ indicatorspecifieke concentratie-/geluidklasse
→ ruimtelijke overlay met woningpunten
→ aantal woningen per contourklasse
→ woninggewogen blootstellingsfactor
→ inverse deelscore
→ kwaliteitsprofielnormalisatie
→ GGO score-resultaat (0–10)
→ bruikbaar als properties van de bestaande GGO JSON-FG-feature
```

## Wat is inhoudelijk verbeterd?

- `core.dwelling-set` maakt de te tellen woningen expliciet.
- `core.dwelling-count-distribution` bewaart aantallen én aandelen woningen per klasse.
- `core.dwelling-weighted-score-result` bewaart alle tussenuitkomsten en de formule.
- `transform.no2-dwelling-score` voert de volledige NO₂-keten uit, inclusief point-in-polygon-overlay.
- NO₂ ondersteunt zowel SRM1- als SRM2-contourbronnen via hetzelfde scoreprofiel.
- De vijf geluidsindicatoren, PM10 en PM2,5 hebben woninggewogen resultaatprofielen gekregen.
- Niet-woninggebaseerde indicatoren zijn bewust niet kunstmatig naar woningtelling omgezet.

## NO₂-classificatietabel

De 12 concentratieklassen en categoriewegingen zijn overgenomen uit de aangeleverde GGO-tabel (`sources/no2-method-table.png`). De tabel noemt ook:

`deelscore = 1 / (Σ(aantal woningen × weegfactor) / totaal aantal woningen)`

en vervolgens een normalisatie naar score 6 met een kwaliteitsprofielweegfactor. Omdat de aangeleverde afbeelding geen eenduidige productiewaarde voor die tweede parameter bevat, is `profileReferenceFactor` expliciet gemaakt. De demo gebruikt `0.2` met `parameterStatus: illustrative`; die waarde moet vóór productie inhoudelijk worden vastgesteld.

## Uitvoerbare demo

```bash
python _sources/transform/no2-dwelling-score/transforms/no2_dwellings_to_score.py \
  < demo/no2-dwelling-chain/01-input-sensorthings-contours-and-dwellings.json
```

De demo gebruikt 100 synthetische woningen, verdeeld over vier NO₂-contouren. `03-jsonfg-feature.json` toont dat exact hetzelfde score-resultaat ongewijzigd onder `properties` van een JSON-FG Feature past. Er worden geen feitelijke Utrechtse meetgegevens gepresenteerd.

## Indicatorstatus

Zie `indicatoren.csv`. Alleen NO₂ bevat in dit pakket een volledig getranscribeerde classificatietabel. Voor geluid, PM10 en PM2,5 staat de woninggebaseerde structuur klaar, maar de officiële gewichten en profielreferentiefactoren zijn niet verzonnen.

## Publicatie

Plaats de bronmap in een OGC Building Blocks-registerrepository, voer de officiële postprocessor uit en controleer de geïmporteerde identifier `ogc.api.sta.Observation`. Alle blokken hebben voorlopig status `under-development` en scope `unstable`.
