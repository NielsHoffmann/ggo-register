# GGO-set van geclassificeerde observaties

Dit blok maakt de ontbrekende tussenlaag expliciet tussen een gemeten of getelde observatie en een GGO-score.
Iedere invoerobservatie bevat:

- `observationId`: herleidbare bronobservatie;
- `class`: de klasse uit de indicatorspecifieke tabel;
- `classificationRule`: de rij of regel die de classificatie motiveert;
- `partialScore`: de scoreklasse die de tabel aan die observatie toekent;
- `count`: het aantal objecten waarop de observatie betrekking heeft.

De bijbehorende transformatieblokken berekenen de indicatorscore als gewogen gemiddelde van de deelscores en bewaren deze gegevens in het score-resultaat. De bron voor de classificatie is de [technische beschrijving](https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html).
