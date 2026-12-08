# NO₂: contouren en woningen naar score

Deze transformatie vult de ontbrekende GGO-systematiek expliciet in:

```text
SensorThings NO₂-contourwaarnemingen
→ classificatie van de concentratiewaarde
→ ruimtelijke koppeling van woningen aan contouren
→ aantal woningen per concentratieklasse
→ Σ(aantal woningen × categorieweging) / totaal aantal woningen
→ inverse deelscore
→ kwaliteitsprofielnormalisatie naar score 0–10
```

De NO₂-categoriegewichten zijn letterlijk overgenomen uit de aangeleverde tabel. De aparte `profileReferenceFactor` staat als parameter in de invoer, omdat de tabelafbeelding wel de formule maar geen eenduidige productiewaarde voor die kwaliteitsprofielparameter publiceert. De demo gebruikt daarom `parameterStatus: illustrative`.
