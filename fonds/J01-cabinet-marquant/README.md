# Cabinet marquant · versement J01

Ce dossier rassemble les 12 pièces historiques décrites dans [LIRE-MOI.md](LIRE-MOI.md). Le relevé des provenances, attributions et droits figure dans [SOURCES.md](SOURCES.md). Ces deux notices ont été copiées depuis l’archive jointe; le présent README et [manifest.csv](manifest.csv) documentent leur conservation dans le dépôt.

Les six images et les deux PDF les plus petits sont conservés sous leurs noms d’origine. Quatre PDF sont conservés en fragments binaires, selon la convention déjà utilisée dans `fonds/P22-herbier-darwin`. Les fragments ne sont pas des documents lisibles séparément; leur concaténation restitue les octets originaux.

## Réassemblage des PDF

Depuis ce dossier, exécuter :

```sh
cat 06-inventaire-diamants-garde-meuble-1791.pdf.part01 06-inventaire-diamants-garde-meuble-1791.pdf.part02 > 06-inventaire-diamants-garde-meuble-1791.pdf
cat 07-bapst-vol-garde-meuble-1889.pdf.part01 07-bapst-vol-garde-meuble-1889.pdf.part02 > 07-bapst-vol-garde-meuble-1889.pdf
cat 11-manuel-artilleur-1794.pdf.part01 11-manuel-artilleur-1794.pdf.part02 > 11-manuel-artilleur-1794.pdf
cat 12-armoire-de-fer-quatrieme-recueil-1793.pdf.part01 12-armoire-de-fer-quatrieme-recueil-1793.pdf.part02 12-armoire-de-fer-quatrieme-recueil-1793.pdf.part03 > 12-armoire-de-fer-quatrieme-recueil-1793.pdf
```

Les SHA-256 ci-dessous portent sur les PDF complets réassemblés. Le fichier `SHA256SUMS` à la racine contrôle chaque fragment séparément.

| PDF original | Octets | Fragments | SHA-256 après réassemblage |
|---|---:|---|---|
| 06-inventaire-diamants-garde-meuble-1791.pdf | 13747295 | 10000000 + 3747295 | cac79c0ff6399555cfd58e1a198f06e2d5684d36d7ae4d2548a50717c3948488 |
| 07-bapst-vol-garde-meuble-1889.pdf | 14195482 | 10000000 + 4195482 | e067f49c385ab165583c7d9a717f9918f262450bd1526b1c07348910139d597e |
| 11-manuel-artilleur-1794.pdf | 18788452 | 10000000 + 8788452 | 255154ab33db991cd5b3e0a92f2d609074b467ab7050b0606763a000561e1479 |
| 12-armoire-de-fer-quatrieme-recueil-1793.pdf | 23005334 | 10000000 + 10000000 + 3005334 | 47c302488f57cadae9aab40497462fb347e1745d234e90dfe98d3e732411104d |

## Versements documentaires

Chaque pièce a reçu son propre commit sur `main` :

| Pièce | Commit |
|---|---|
| 01 · Commerce des esclaves · Froger et de Fer (1699) | [751a33b](https://github.com/danielfebrero/bibliotheque-imperiale/commit/751a33bcab624b1b911a2c18c6d45af3b9826371) |
| 02 · La Traite de nègres · Feldtrappe (vers 1820) | [3a8fdd7](https://github.com/danielfebrero/bibliotheque-imperiale/commit/3a8fdd72063934e2eb0a14c3a2120698fca760bb) |
| 03 · Réflexions sur le Code noir (1790) | [7f28eec](https://github.com/danielfebrero/bibliotheque-imperiale/commit/7f28eecad51954c81a4b82c2c20f687049ba32cc) |
| 04 · Exécution de Louis XVI · Carnavalet | [537071b](https://github.com/danielfebrero/bibliotheque-imperiale/commit/537071bd0b9b105d4f15092e91c8d3a73310d6d9) |
| 05 · Exécution de Louis XVI · gravure anglaise (1798) | [5491c4a](https://github.com/danielfebrero/bibliotheque-imperiale/commit/5491c4a32f89bc3469516f7a3bfb971eb6bee56d) |
| 06 · Inventaire des diamants du Garde-Meuble (1791) | [533b871](https://github.com/danielfebrero/bibliotheque-imperiale/commit/533b8718af585bc85e67a0af7408d9d0a95b5b51) |
| 07 · Germain Bapst · Histoire des joyaux (1889) | [ef45aa8](https://github.com/danielfebrero/bibliotheque-imperiale/commit/ef45aa8f5ce1614313cb0a55d831516d92f79f85) |
| 08 · Entrée des monuments des sciences et arts · Berthault (1798) | [29ace94](https://github.com/danielfebrero/bibliotheque-imperiale/commit/29ace94a07d3154ba0272d4cc59c94584255ed37) |
| 09 · Tolentino · commission des arts (1797) | [3a33400](https://github.com/danielfebrero/bibliotheque-imperiale/commit/3a3340092a1f0accae18ef34efb99bf42b31fdbe) |
| 10 · Canon de 16 · système Gribeauval (1897) | [e3e77d0](https://github.com/danielfebrero/bibliotheque-imperiale/commit/e3e77d09d1e1f18b86d9536fe5c51ee11c105583) |
| 11 · Théodore Durtubie · Manuel de l’artilleur (1794–1795) | [35defe8](https://github.com/danielfebrero/bibliotheque-imperiale/commit/35defe8a83af15d3b751f1dea85665ffbfcf26b1) |
| 12 · Quatrième recueil de l’armoire de fer (1793) | [2f76fc1](https://github.com/danielfebrero/bibliotheque-imperiale/commit/2f76fc115b96fa07b3bc19d3490d4b9861b867bb) |

Le manifeste local décrit les 17 fichiers de pièces stockés dans le dépôt (les quatre PDF longs représentent neuf fragments). Le manifeste global et `SHA256SUMS` assurent le contrôle croisé avec le reste de la bibliothèque.
