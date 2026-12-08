# Woninggewogen GGO-score

De rekenketen is volledig controleerbaar:

1. `weightedSum = Σ(dwellingCount × categoryWeight)`;
2. `weightedExposureFactor = weightedSum / totalDwellings`;
3. `inversePartialScore = 1 / weightedExposureFactor`;
4. `score = clamp((inversePartialScore / profileReferenceFactor) × 6, 0, 10)`.

De score is dus niet de eenvoudige gemiddelde waarde van losse observaties. Woningen zijn de gewichten; de categoriegewichten komen uit de indicatorspecifieke tabel.
