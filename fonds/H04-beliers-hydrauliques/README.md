# H04 · Béliers hydrauliques, de Montgolfier aux Ayères de Passy

## Le bélier de Passy

Aux **Ayères d’en Bas**, un bélier hydraulique remontait l’eau de la source des Bennevys sur environ **80 m**, d’après le témoignage recueilli par Culture, Histoire et Patrimoine de Passy. L’extrait public relate l’achat d’un appareil chez Deloule à Lyon vers 1912, une demande de pièces envoyée par Henri Soudan en 1955 et un fonctionnement encore constaté en 2011. Les 80 m sont une hauteur rapportée. Le point de référence de cette hauteur, la chute motrice et les débits restent à établir. [Extrait de Vatusium n° 14](https://www.histoire-passy-montblanc.fr/nos-publications/notre-revue-vatusium-10-a-13/vatusium-n%C2%B0-14/leau-en-ahier-den-bas-et-le-belier/)

À **Cry, Reignier-Ésery**, la commune décrit un autre bélier qui alimente un château d’eau situé environ **30 m plus haut**, à **300 m de distance**. Cela donne un second cas haut-savoyard de refoulement à distance. Le débit propre à Cry reste à retrouver. [Commune de Reignier-Ésery, rubrique « Forge ou four de Cry »](https://www.reignier-esery.com/mon-quotidien/culture/patrimoine/)

## Pièces conservées

| Pièce | Copie et lecture |
| --- | --- |
| [Planche II du bélier de Montgolfier](montgolfier-planche-II-an-XI.pdf) | Vue PDF 37 extraite du tome XIII du *Journal des mines*, n° 73, vendémiaire an XI (1802). La gravure de Maleuvre montre en coupe la conduite, les soupapes et le réservoir d’air. Le texte associé commence à la p. 42 imprimée. [Volume source](https://annales.ensmp.fr/numeros/Journ_13_1802_03.pdf#page=37) |
| [Montgolfier, Sur le bélier hydraulique](montgolfier-memoire-1803.pdf) | Fac-similé de diffusion de 8 vues conservé à l’octet près. Le mémoire occupe les p. 23–37 du tome XV, n° 85, 1803. La description, l’exemple en pieds et pintes et les dimensions proposées se lisent notamment aux p. 24–29. [Sommaire du Journal des mines](https://www.annales.org/archives/annales/1803-1804-1/) |
| [Nouvelles expériences sur le bélier hydraulique de Montgolfier](essais-beliers-1805.pdf) | Fac-similé de diffusion de 4 vues conservé à l’octet près. Les p. 19–24 du tome XVIII, an XIII (1805), reprennent la *Correspondance sur l’École polytechnique*. Les trois essais chiffrés se lisent aux p. 22–24. [Sommaire du Journal des mines](https://www.annales.org/archives/annales/1804-1805-2/) |
| [Ernest Bollée fils, Construction spéciale de béliers-hydrauliques](bollee-catalogue-cnum-M11114.pdf) | PDF de diffusion Cnum de 42 vues, complet et conservé à l’octet près. Le catalogue est daté d’environ 1900 par le Cnum. Les vues PDF 6 et 9–13 donnent une gravure d’implantation et le questionnaire de devis. Les vues 15–39 énumèrent les installations du fabricant. [Notice Cnum M11114](https://cnum.cnam.fr/pgi/redir.php?ident=M11114) |

Les imprimés du *Journal des mines* relèvent du domaine public. Crédit des fac-similés à la Bibliothèque de Mines Paris et aux *Annales des mines*. Le catalogue Bollée porte la cote **CNAM-MUSEE EN0.4-BOL**. Crédit **Cnum - Conservatoire numérique des Arts et Métiers - https://cnum.cnam.fr**. Le Cnum autorise la réutilisation non commerciale de cette catégorie de reproductions avec mention de source. Les tailles, empreintes SHA-256 et URL des copies figurent au [manifeste](../../manifest-fichiers.csv). [Conditions du Cnum](https://cnum.cnam.fr/RUB/Conditions_d_utilisation.php)

## Trois essais vérifiables

Le compte rendu de 1805 donne les volumes et les hauteurs de trois essais. La dernière colonne applique aux valeurs imprimées le rapport énergétique décrit dans le texte, soit le volume refoulé multiplié par sa hauteur, divisé par le volume moteur multiplié par la chute.

| Site | Durée | Chute | Hauteur de refoulement | Volume moteur | Volume refoulé | Rapport imprimé | Rapport recalculé |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Avilly, près de Senlis | 3 min | 3 pieds 2 pouces | 14 pieds 2 pouces | 1 639 L | 268 L | 62 % | 73,1 % |
| École polytechnique | 10 min | 1,82 m | 11,66 m | 493,7 L | 51,8 L | 45 % | 67,2 % |
| Bélier de Montgolfier, Paris | 10 min | 2,60 m | 16,06 m | 676 L | 62,4 L | 57 % | 57,0 % |

Le troisième essai restitue le rapport publié à l’arrondi près. Il correspond à **6,24 L/min refoulés**, mesurés pendant dix minutes. L’origine des deux autres écarts reste à établir. Les données et les rapports imprimés sont conservés tels qu’ils se lisent aux [p. 22–24 du fac-similé](essais-beliers-1805.pdf#page=3).

## Ordre de grandeur pour Globe Tree

Pour estimer le volume quotidien, relever le débit qui entre dans la conduite motrice, la chute verticale entre la prise d’eau et le bélier et la hauteur verticale du bélier au réservoir. Avec le débit d’entrée en L/s et les deux hauteurs en mètres, l’estimation en L/j est `86 400 × rendement × débit d’entrée × chute / hauteur de refoulement`. La formule prend le bélier comme référence pour la hauteur de refoulement. Le questionnaire Bollée, lui, donne une hauteur d’ascension mesurée depuis le plan d’eau amont. [NC State Extension, équation 1](https://content.ces.ncsu.edu/hydraulic-ram-pumps) · [Catalogue Bollée, vues 11–12](bollee-catalogue-cnum-M11114.pdf#page=11)

| Débit moteur supposé | Chute supposée | Rendement supposé | Refoulement depuis le bélier | Volume estimé sur 24 h |
| ---: | ---: | ---: | ---: | ---: |
| 0,25 L/s | 2 m | 0,60 | 10 m | 2 592 L |
| 0,25 L/s | 2 m | 0,60 | 20 m | 1 296 L |
| 0,25 L/s | 2 m | 0,60 | 80 m | 324 L |

Ces scénarios supposent un fonctionnement continu. Le débit de 0,25 L/s correspond au minimum annoncé pour le plus petit modèle Bollée en régime continu. Pour un site Globe Tree, le débit d’étiage, les pertes de charge et la courbe du modèle retenu permettront de resserrer l’estimation. [Globe Tree, cote N01](../N01-globe-tree/README.md) · [Catalogue Bollée, vue 9](bollee-catalogue-cnum-M11114.pdf#page=9)

## Recherche du plan de Passy

- **P50 · Installation des Ayères d’en Bas.** Les p. 40–41 de *Vatusium* n° 14 sont le point d’entrée pour les documents iconographiques et pour identifier les originaux de la correspondance de 1955. Les pièces recherchées sont le plan coté de pose, la référence du modèle et un relevé de débit ou procès-verbal d’essai. [Sommaire de Vatusium n° 14](https://www.histoire-passy-montblanc.fr/nos-publications/notre-revue-vatusium-10-a-13/vatusium-n%C2%B0-14/)
- **P51 · Documentation Deloule.** Un exemplaire du *Tarif n° 8, Pompes et Robinetterie pour Eau*, Lyon, vers 1900–1910, 123 p., est signalé par la librairie Alain Brieux sous la référence **100298**. Vérifier dans le sommaire ou les planches si les béliers figurent dans ce tirage. Une marque, une référence de pièce ou une cote portée sur la correspondance pourrait rattacher une planche à l’appareil des Ayères. [Notice de l’exemplaire](https://www.alainbrieux.com/tarif-n-8-pompes-et-robinetterie-pour-eau-ako100298.html)

### Premières vues du tarif et dossier d’entreprise

**P50 · Dossier localisé par son index.** Le répertoire des Archives du département du Rhône et de la métropole de Lyon localise le dossier « Deloule et Proton de la Chapelle », fabrique de pompes et robinetterie au 17 route de Vienne à Lyon, sous **130 W 80, dossier n° 1944**. Le nombre 1944 est le numéro du dossier. L’entrée d’index a été lue. Le dossier et le relevé de ses pièces restent à consulter. Aucun document consulté ne relie cette raison sociale à la commande des Ayères ou au courrier de 1955. Chercher dans le relevé des pièces les dates extrêmes, un catalogue, une nomenclature ou un plan de bélier. Le plan coté de Passy, ses débits et les originaux de 1955 restent recherchés. [Répertoire 130 W, index des entreprises](https://archives.rhone.fr/media/3a264007-da03-425d-b3c4-8ec9f2d2f2a1.pdf)

**P51 · Exemplaire localisé et consulté en partie.** La couverture de l’exemplaire Alain Brieux, réf. **100298**, porte « Album n° 8 ». Trois pages imprimées ont été lues sur les photographies de la librairie : bouches d’arrosage et d’incendie (p. 29), pompe à chapelet à manège et à bras, modèle 676 (p. 83), et pièces de pompes et soupapes de puits (p. 99). Le tableau de débit de la p. 83 concerne la pompe à chapelet. Le sommaire et les autres pages restent à consulter pour savoir si l’album contient des béliers. Aucun fac-similé n’a été conservé dans le fonds. [Couverture et pages photographiées](https://www.alainbrieux.com/tarif-n-8-pompes-et-robinetterie-pour-eau-ako100298.html)

[Observations et sources](../../catalogue/observations.csv) · [Atlas](../../ATLAS.md#béliers-hydrauliques-en-haute-savoie)
