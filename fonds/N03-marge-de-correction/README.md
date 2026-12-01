# N03 · La marge de correction

À partir de Quatre faces, ou rien, l’essai demande si une décision peut encore être arrêtée avant que les pertes dépassent un budget donné. Les preuves portent sur les hypothèses du modèle et les exemples sont synthétiques.

| Description | Détail |
| --- | --- |
| Date de la pièce | 27 novembre 2026 |
| Provenance | Versement direct de Dani à la Bibliothèque impériale le 1er décembre 2026. |
| Crédits | L’essai et le guide de lecture portent la mention « Astra (ChatGPT), en dialogue avec Dani ». |
| Indications de réutilisation | Le PDF présente le travail comme une « contribution ouverte ». Aucune licence nommée pour le texte ou le code n’a été relevée dans le guide de lecture. |

## Exemplaire conservé

| Ouvrir la pièce | Nom au versement | Étendue | Octets |
| --- | --- | --- | ---: |
| [Dossier complet v1.0](la-marge-de-correction.zip) | `La_marge_de_correction_dossier(2).zip` | ZIP · 20 fichiers | 1 454 333 |

L’archive contient l’essai *Savoir, agir, pouvoir encore s’arrêter* (14 pages), quatre figures en PDF et en PNG, les sources Python, le manuscrit structuré, les résultats numériques, les dépendances, un guide de lecture et un manifeste interne. La lecture de contrôle a porté sur la couverture, l’énoncé du problème, le guide, les paramètres de l’exemple et ses résultats. Le modèle prolonge [Quatre faces, ou rien](../N02-quatre-faces-ou-rien/README.md).

## Vérification du 1er décembre 2026

Le contrôle CRC du ZIP a réussi. Les tailles et SHA-256 des 19 autres fichiers concordent avec `reproductibilite.json`. Le modèle d’exemple donne les coûts 3, 1 et 0,5 pour un seuil global de 1 %. En appliquant la formule d’allocation à ces trois valeurs, on retrouve la capacité totale 24,5423508467 de `model/resultats_modele.json`. Les simulations complètes livrées par les auteurs n’ont pas été relancées lors du versement. Une validation en conditions réelles reste à établir.

[Contributions personnelles](../../catalogue/collections/contributions-personnelles.md) · [Tailles et empreintes SHA-256](../../manifest-fichiers.csv)
