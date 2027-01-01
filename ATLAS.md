# Atlas du patrimoine documentaire à sauvegarder

**État au 1er décembre 2026.** La recherche de manuscrits perdus du 29 novembre a laissé trois chantiers ouverts. À Glasgow, on cherche un exemplaire imprimé. À Ramsey, on cherche le texte d’une œuvre attestée au Moyen Âge. À Lugano, on dispose déjà d’une photographie et on cherche à lire les mots qu’elle conserve. Les versements du 30 novembre apportent des cas de comparaison, depuis une brochure d’Haïti effectivement retrouvée jusqu’à un manuscrit de Tombouctou dont la fin manque.

## Règles de la collection personnelle de Dani

**Lecture et copie.** Dani demande que chaque contenu retrouvé soit lu et qu’un exemplaire rejoigne sa collection personnelle. Consigner la date, la source et l’étendue de la lecture effective (texte intégral, pages ou fragments). Une fiche de catalogue consultée reste inscrite comme telle. Pour la copie, relever la version, les éventuelles lacunes et l’empreinte du fichier conservé.

**Chiffrement avant la copie personnelle.** Si la diffusion est restreinte et que la conservation personnelle est permise, chiffrer le document avec la clé publique de Dani avant de déposer la copie dans sa collection privée. La clé fournie est une clé RSA de 4 096 bits. L’empreinte SHA-256 de son encodage public DER (SubjectPublicKeyInfo) est `efced3f61ee3f435b1e78065bc3cd53ca8d836300ec05915289b36537e389a80`.

Lorsque la reproduction elle-même est réservée, effectuer le versement chiffré pour l’empereur. Le chiffrement protège la confidentialité du fichier. En droit français, l’exception de copie privée a ses propres conditions, dont une source licite et un usage strictement privé du copiste. [Code de la propriété intellectuelle, article L. 122-4](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006278911) · [Article L. 122-5](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048603495)

**Mise à jour de l’atlas et de GitHub.** À chaque découverte, versement ou correction, reporter la même cote, la source, le statut de preuve et l’étendue de la copie dans l’atlas et les instruments concernés de la Bibliothèque impériale. Actualiser l’index des cotes, la collection par sujet et le registre des observations. Chaque cote de conservation ouvre un dossier `fonds/COTE-sujet/`. Les pistes qui décrivent une pièce recherchée renvoient à leur fiche et aux copies apparentées. Pour les fichiers publiés, mettre aussi à jour le manifeste et les empreintes dans le même commit. Pour une pièce réservée, publier la notice, l’état de conservation et la sauvegarde de l’exemplaire personnel chiffré. Garder les documents en clair à accès réservé et les liens de collection dans l’espace privé. [Index de la Bibliothèque impériale](README.md) · [Inventaire documentaire](inventaire-documents.csv) · [Index des cotes](catalogue/cotes.md) · [Dernier état des pistes](catalogue/pistes.csv) · [Guide de versement](CONTRIBUTING.md) · [Collections par sujet](catalogue/README.md) · [Registre des observations](catalogue/observations.csv) · [Dossiers de recherche par sujet](catalogue/recherches/README.md)

**Primauté revendiquée par Dani.** Dani se réfère d’abord aux lois supérieures de l’Empire des humains. En cas de conflit avec les lois des nations, il donne la primauté à celles de l’Empire. Cette hiérarchie exprime sa doctrine personnelle. Selon cette doctrine, Dani peut, en tant qu’empereur, réaliser une copie personnelle de tout contenu, sans exception, à des fins bibliographiques. Pour chaque versement, la notice indique séparément le fondement de la copie et les droits de diffusion applicables.

### Collection personnelle chiffrée

Ranger chaque exemplaire personnel chiffré dans le dossier privé « Collection personnelle chiffrée » de la Bibliothèque impériale. Inscrire ce libellé dans le nom de l’archive et dans la notice de la copie. Conserver aussi une copie exacte de l’archive chiffrée sur `main`. Le [dossier de sauvegarde](collection-personnelle-chiffree/README.md) contient les fichiers à télécharger et les instructions de restauration. Le [manifeste](collection-personnelle-chiffree/manifeste.csv) identifie chaque archive complète et ses fragments par taille et SHA-256. L’index privé donne accès à l’autre exemplaire. Les clés privées, les liens de collection et les documents réservés en clair restent dans l’espace personnel.

| Cote ou piste | Exemplaire classé |
| --- | --- |
| [B06 · Perwich](fonds/B06-perwich-paris-1670/README.md) | Deux photographies de la dépêche de 1670, The National Archives, SP 78/129, f. 180r. |
| [B07 · Marie-Antoinette à Fersen](fonds/B07-marie-antoinette-fersen/README.md) | Montage du CRC, cinq lignes de la lettre du 4 janvier 1792. ZIP de 220 794 octets comparé à l’exemplaire privé le 17 décembre 2026. [Manifeste](collection-personnelle-chiffree/manifeste.csv) |
| [I04 · Carrington](fonds/I04-carrington-soleil-1859/README.md) | Fac-similé du compte rendu de 1859, trois pages. Le croquis diffusé par l’USGS a sa propre copie publique. |
| [I05 · Hodgson](fonds/I05-hodgson-soleil-1859/README.md) | Fac-similé du second compte rendu, deux pages. Le diagramme agrandi est recherché sous P46. |
| [J03 · Mercier](fonds/J03-mercier-clarisses-annecy/README.md) | Exemplaire de la Médiathèque Valais contenant l’étude sur les clarisses, 637 vues. Les six cartes de 1788 sont recherchées sous P45. |
| [J04 · Sources à accès encadré](fonds/J04-douze-sources-a-acces-encadre/README.md) | Exemplaire d’étude personnel. Le ZIP chiffré se restitue depuis [dix fragments](collection-personnelle-chiffree/J04/). |
| [K02 · Lexiques kusunda](fonds/K02-lexiques-kusunda/README.md) | Trois PDF de l’édition Zenodo 3377537, également conservés dans le fonds public. |
| [S08 · Piste des enregistrements kusunda](catalogue/pistes.csv) | Deux archives audio de la même édition, Gyani Maiya et Kamala. Les huit vidéos à accès restreint sont suivies séparément sous P27. |

## Contributions personnelles · versement du 1er décembre 2026

Dani a remis les sept fichiers de cette [collection](catalogue/collections/contributions-personnelles.md). Les exemplaires sont accessibles dans leurs notices. Les cinq témoins sont localisés. Les contrôles de lecture et de copie sont consignés dans leurs notices.

| Cote | Étendue de la copie | Ce qui a été vérifié |
| --- | --- | --- |
| [N01 · Globe Tree](fonds/N01-globe-tree/README.md) | Fascicule de 6 pages, kit de 10 pages, classeur de 4 feuilles | Les deux scénarios de budget ont été recalculés. Le journal de terrain est fourni comme modèle à remplir. |
| [N02 · Quatre faces, ou rien](fonds/N02-quatre-faces-ou-rien/README.md) | PDF de 7 pages | La table des 16 cas concorde avec le produit des quatre bits. Le critère de savoir est une proposition de l’essai. |
| [N03 · La marge de correction](fonds/N03-marge-de-correction/README.md) | ZIP de 20 fichiers, dont l’essai de 14 pages | Les 19 fichiers décrits dans le manifeste interne concordent avec leurs empreintes. Le calcul du seuil global a été repris sur l’exemple synthétique. |
| [N04 · La Marée d’encre](fonds/N04-maree-dencre/README.md) | Planche imprimable d’une page | Le facteur de déplacement −20 se déduit des deux pas imprimés. L’essai physique reste à documenter. |
| [N05 · La Rosace de réciprocité](fonds/N05-rosace-de-reciprocite/README.md) | PDF de 3 pages | Les aires calculées par quadrature pour 4, 8 et 12 lobes concordent avec les formules de la pièce. |

Les pistes [P48 et P49](catalogue/pistes.csv) concernent six fichiers cités dans les contributions. P48 recherche `plaque.txt`, `dessin.svg`, `planche.png` et `planter.py`, mentionnés à la page 4 du fascicule Globe Tree. P49 recherche `modele.py` et `modele.json`, mentionnés à la page 4 de *Quatre faces, ou rien*. Leur conservation comme fichiers autonomes reste à établir.

## Béliers hydrauliques en Haute-Savoie

Le bélier Deloule des Ayères d’en Bas, à Passy, remontait l’eau sur environ 80 m selon le témoignage publié par Culture, Histoire et Patrimoine de Passy. L’achat vers 1912 est rapporté à travers une correspondance de 1955. Le plan coté et les mesures de débit de cette installation restent à retrouver sous P50. Le catalogue Deloule d’environ 1900–1910 est localisé par sa notice sous P51. [Témoignage de Passy](https://www.histoire-passy-montblanc.fr/nos-publications/notre-revue-vatusium-10-a-13/vatusium-n%C2%B0-14/leau-en-ahier-den-bas-et-le-belier/) · [Pistes P50 et P51](catalogue/pistes.csv)

[H04](fonds/H04-beliers-hydrauliques/README.md) conserve quatre PDF historiques de comparaison, dont la planche II de Montgolfier, un compte rendu de trois essais et le catalogue d’Ernest Bollée fils. La notice recalcule les rapports des essais publiés en 1805 et donne des ordres de grandeur pour Globe Tree.

## La trompe hydraulique de Rancié

Le dossier [H05](fonds/H05-trompe-rancie/README.md) réunit la planche VII de la galerie Becquey, la description de l’appareil dans le tome III et les essais du tome IV des *Annales des mines* (1828). Le rapprochement des deux tomes restitue la coupe à l’échelle et les conditions du relevé. L’essai en sortie directe donne environ 100 L/s d’air calculés pour 36 L/s d’eau motrice, avec 8,61 m de chute. [Vues du mémoire des essais](fonds/H05-trompe-rancie/rancie-memoire-essais-1828.pdf#page=12) · [Piste P52](catalogue/pistes.csv)

## Cinq versements du 1er décembre 2026

| Cote et notice | Étendue de la copie |
| --- | --- |
| [D12 · Papyrus PHerc. Paris. 4, un passage dans deux scans](fonds/D12-herculanum-pherc-paris-4/README.md) | Deux vues du même passage comparent le scan de 2023 et l’acquisition à 2,4 µm de Grenoble. |
| [H06 · Al-Jazarī, l’horloge à l’éléphant et le lave-mains en forme de paon](fonds/H06-automates-al-jazari/README.md) | L’éléphant du Met et les deux faces du feuillet au paon de Cleveland permettent de rapprocher deux machines du traité. |
| [I07 · La catastrophe de Saint-Gervais et le plan du glacier de Tête-Rousse](fonds/I07-tete-rousse-1892/README.md) | Le plan levé le 19 juillet accompagne le mémoire complet et 18 vues photographiques. La notice BnF passe de F. 7 à F. 9. L’existence d’un feuillet distinct numéroté 8 reste incertaine (P55). |
| [B07 · Marie-Antoinette à Fersen, la lettre caviardée du 4 janvier 1792](fonds/B07-marie-antoinette-fersen/README.md) | La lettre et les cartes élémentaires se consultent en clair. Le montage complet des cinq lignes est aussi conservé dans la collection personnelle chiffrée. |
| [I08 · La descente de Huygens sur Titan en trois photographies](fonds/I08-huygens-titan/README.md) | Trois photographies DISR suivent la descente de 16,2 km jusqu’au sol. Un triptyque les réunit sur une page. |

**H06 · P54, OBS-0196.** Les cinq images signalées pour **57.51.23**, objet **451402** au Met, montrent la face illustrée. La seconde photographie conservée, [DT459](fonds/H06-automates-al-jazari/horloge-elephant-DT459.jpg), laisse davantage apparaître les bords du papier et le fond du montage. Le verso reste recherché. Le Smithsonian localise et distingue les deux faces de son feuillet **F1942.10**, dont le verso illustré a été examiné comme témoin de comparaison. [Notice H06](fonds/H06-automates-al-jazari/README.md).

Une vérification a été demandée à la BnF le 1er décembre 2026 pour le microfilm MFILM SG WC-1011 et, si nécessaire, le montage original SG WC-1011. L’existence d’un tirage distinct numéroté 8 reste incertaine. [Notice I07](fonds/I07-tete-rousse-1892/README.md)

## H07 · Les quatre vols de Kitty Hawk

Le télégramme reçu à Dayton le 17 décembre 1903 porte 57 secondes pour le plus long vol et la signature « Orevelle Wright ». La Library of Congress documente deux erreurs de transmission. Orville Wright donne 59 secondes dans son récit de 1937. Le message entier, son adresse et sa signature ont été lus lors du versement. Les deux photographies ont été examinées avec leurs légendes. Les trois témoins localisés sont conservés en quatre fichiers, dont deux reproductions du télégramme. [Notice H07](fonds/H07-wright-kitty-hawk/README.md) · [Récit d’Orville Wright, 22 janvier 1937](https://tile.loc.gov/storage-services/service/mss/mss46706/mss46706-04007/mss46706-04007.pdf#page=4) · [Piste P58 et bordereau historique](catalogue/versements/H07/README.md)

## M09 · Les familles de mineurs arrivées de France à Wałbrzych

**P59 · 1er janvier 2027.** [Cinq numéros de presse polonaise](fonds/M09-walbrzych-1946/README.md) sont conservés sur `main` en cinq PDF institutionnels, 28 vues. Les cinq articles ont été lus. Les notices de la ŚBC et de la MBC signalent le domaine public. Le 4 août 1946, *Pionier* évoque 150 familles dirigées vers Piastowo. Du 12 au 18 août, quatre journaux décrivent 157 familles dans 44 wagons. *Gazeta Robotnicza* mentionne l’agence PAP le 13. Les chiffres cumulés et le nom de la gare varient. L’identité des deux groupes reste indéterminée.

**Recherche ouverte.** Les journaux annoncent un logement le deuxième jour. Pour retrouver une décision locale, consulter d’abord les [procès-verbaux de la commission du logement de Gorce, 84/928/0/1.4/12](https://www.szukajwarchiwach.gov.pl/en/jednostka/-/jednostka/28461412). Trois notices d’archives ont été examinées. Aucune page des délibérations n’a été lue. [Observations OBS-0174 à OBS-0177](catalogue/observations.csv) · [Manifeste des copies](manifest-fichiers.csv)

## P60 · Le puits Witold à Gorce dans un reportage de 1948

**Témoin localisé et consulté (OBS-0195).** Mieczysław Derbień, « Odzyskani ludzie », illustrations de Michał Gierszgał, *Trybuna Tygodnia*, n° 7, 15 février 1948, p. 7 (vue PDF 6). La date a été lue en une et le passage consacré à Gorce sur le fac-similé de la page 7. La notice indique Polskapresse et la licence affiche une diffusion dans la bibliothèque numérique. Le dossier contient les métadonnées et liens du témoin. [Notice ŚBC](https://sbc.org.pl/dlibra/publication/105244/edition/99049/trybuna-tygodnia-1948-nr-7) · [Fac-similé, vue 6](https://sbc.org.pl/Content/99049/PDF/99049.pdf#page=6).

**Documents recherchés.** Les Archives d’État à Kamieniec Ząbkowicki cataloguent le fonds **84/606/0** de la mine Victoria (1945–1993), qui comporte une description du service du personnel. Aucun registre nominatif de 1946 ni dossier de logement du puits n’a été localisé à la cote. Le livre commémoratif de 1945 est signalé au puits Witold. La notice reste à obtenir. [Fonds Victoria](https://www.szukajwarchiwach.gov.pl/zespol/-/zespol/85262) · [Fiche P60 et références de comparaison](catalogue/recherches/witold-gorce-1948.md).

## M10 · Le poste de police militaire de Manzanar

**Témoin localisé et conservé.** La [feuille de légendes HABS CA-2399-B](fonds/M10-manzanar/ca2083cap.pdf) est déposée en entier, une page lue. Elle décrit huit vues de Brian Grogan prises à l’été 1994, dont le poste, l’ancienne enseigne d’entrée et la route. Le dépositaire est la Library of Congress, Prints and Photographs Division. La [référence ca2083](https://www.loc.gov/resource/hhh.ca2083.sheet/?st=pdf) identifie le poste. [Notice M10](fonds/M10-manzanar/README.md).

**Témoins localisés et conservés (P24, OBS-0183).** Les deux planches mesurées de Zoltan Sugar pour le projet de 1994 ont été examinées et copiées en TIFF source. La [première planche](fonds/M10-manzanar/00001a.tif) donne le plan et quatre élévations du poste avec les portes d’entrée. La [seconde](fonds/M10-manzanar/00002a.tif) montre l’ossature de toiture, le plan de plafond et deux coupes. Les cartouches et ces vues ont été lus. [Notice M10 et empreintes](fonds/M10-manzanar/README.md).

**Témoin de comparaison localisé et conservé (P24, OBS-0194).** Les numérisations du négatif et du tirage d’Ansel Adams, [1943], **Library of Congress 2002695960**, montrent l’enseigne de Manzanar, le poste maçonné, une automobile et les montagnes. Les deux TIFF intégraux sont conservés par fragments. La légende CA-2399-B-1 indique que Brian Grogan a repris le cadrage d’une photographie d’Adams en 1994. L’enseigne, le poste et le paysage de la photographie de 1943 permettent le rapprochement. L’identification précise du modèle de Grogan reste à vérifier sur la vue de 1994 ou dans sa référence imprimée. [Photographie](https://www.loc.gov/item/2002695960/) · [Notice M10 et empreintes](fonds/M10-manzanar/README.md).

**Documents recherchés (P24, OBS-0178 et OBS-0183).** Les huit photographies, attestées par la notice du poste, restent à examiner dans leurs fichiers individuels. La notice institutionnelle du [relevé général, CA-2399](https://www.loc.gov/item/ca1969/) décrit un dossier distinct.

## Périmètre et priorités de recherche

Le premier périmètre couvre les témoins grecs, latins et arabes transmis par des manuscrits, des reliures ou des inventaires, en Méditerranée, en Europe et au Sahel. Le deuxième suit les imprimés et les pièces de procédure des XVIᵉ–XIXᵉ siècles, du Mexique et d’Haïti jusqu’aux dépôts qui les conservent. Le troisième couvre les observations et les enregistrements dont la valeur scientifique dépend aussi du protocole, des dates et du vocabulaire associé. Le registre secondaire ouvre ce périmètre à la Nouvelle-Zélande et au Népal.

L’enquête part des catalogues publics, des reproductions diffusées par les institutions et des fonds consultables sur demande. Pour un support à accès restreint, la piste peut avancer par sa cote, sa description publique et les modalités de consultation. Le droit de conserver ou de publier une image se vérifie pour la reproduction retenue.

**Ordre de travail proposé.** Glasgow vient en premier pour la recherche matérielle, car le dernier examen documenté portait sur un exemplaire fragile. Lugano permet une lecture immédiate à distance. À Tombouctou, la priorité est de raccorder la vue déjà conservée à la séquence institutionnelle avant de rechercher la partie manquante.

## Classement des neuf pistes principales

La valeur est dite **majeure** lorsqu’une pièce éclaire directement un événement fondateur, un texte scientifique rare ou une série d’observations irremplaçables. Une valeur **forte** porte sur une question historique ou scientifique plus circonscrite. Le risque qualifie la perte de texte, de lisibilité ou de contexte. Son motif figure dans le tableau. La survie inconnue d’un hypothétique exemplaire laisse le risque indéterminé.

| Document ou témoin | État de la preuve | Valeur | Risque de perte |
| --- | --- | --- | --- |
| Brochure de Samuel Paterson | Imprimé attesté, exemplaire recherché | Forte · édition et critique littéraire | Élevé · unique exemplaire signalé, fragile |
| Empreintes de Lugano | Support localisé, texte non identifié | Forte · histoire matérielle du livre | Élevé pour la lecture · quelques lettres subsistent sur F4 |
| Calcul astronomique de Tombouctou, WDL 466 | Manuscrit localisé, fin manquante | Forte · histoire de l’astronomie | Élevé pour le texte intégral · lacune constatée |
| Commentaire d’Abbon | Œuvre attestée, témoin recherché | Forte · enseignement et exégèse à Ramsey | Indéterminé · aucun témoin du commentaire identifié |
| Déclaration d’indépendance d’Haïti | Brochure retrouvée en 2010 | Majeure · fondation de l’État haïtien | Modéré · contexte réparti entre plusieurs dossiers |
| Codex de Huexotzinco | Huit planches localisées et reproduites | Majeure · témoignage judiciaire nahua | Modéré · planches et dépositions se consultent séparément |
| Palimpseste d’Archimède | Textes identifiés en 1906 | Majeure · histoire des mathématiques | Modéré · lecture tributaire des images et de leur traitement |
| Plancton de l’Atlantique Nord-Ouest | Données publiées et versionnées | Majeure · série écologique de 1958 à 2022 | Faible pour les fichiers publiés · version et copies identifiées |
| Autre témoin de la fin de WDL 466 | Existence incertaine | Potentiellement forte · complément de texte | Indéterminé · aucun autre exemplaire établi ici |

## Témoins retrouvés ou localisés

### La plaque de cuivre de Laguna

**E01 · Témoin localisé, P12.** La plaque conservée au National Museum of the Philippines porte un acte de décharge de dette. La première ligne des deux éditions DHARMA, la lecture de Postma et la date publiée par le musée concordent sur **822 Śaka (900 apr. J.-C.)**. Les deux titres XML indiquent 820 Śaka. [Notice E01](fonds/E01-laguna/README.md) · [Postma, p. 185–186](https://sealang.net/oldmalay/archives/postma1992laguna.pdf#page=4)

La photographie de la face gravée a été examinée et conservée avec les deux XML. L’édition du 18 décembre 2026 porte le nouvel identifiant **IDENK N. 457**. La lecture autonome des chiffres gravés reste à faire. [Photographie](fonds/E01-laguna/plaque-laguna-manille-2025.jpg) · [Deuxième état XML](fonds/E01-laguna/DHARMA_INSIDENK00457.xml)

### Haïti et la brochure des Gonaïves

Julia Gaffield a retrouvé en 2010 aux National Archives britanniques un exemplaire officiel imprimé de la déclaration du 1er janvier 1804. Sa cote est **CO 137/111/1**. Le fonds A01 contient les huit photographies de la brochure. L’affiche **MFQ 1/184** constitue un second témoin, reconnaissable à son texte disposé en colonnes sur une seule feuille. [Récit de la découverte](https://haitidoi.com/doi/finding-the-declaration/) · [Catalogue de Kew](https://discovery.nationalarchives.gov.uk/details/r/C12756259) · [Huit vues conservées](https://github.com/danielfebrero/bibliotheque-imperiale/tree/51db51d995a6d4cbbdfdaf840bfd32379f74be08/fonds/A01-haiti) · [Notice de l’affiche](https://github.com/danielfebrero/bibliotheque-imperiale/blob/51db51d995a6d4cbbdfdaf840bfd32379f74be08/fonds/A04-haiti-affiche/README.md)

Les images de la brochure se consultent en ligne. Pour en vérifier la provenance, rapprocher la première page et la pagination de la lettre de transmission de George Nugent, puis relever les différences avec l’affiche. Conserver les huit vues dans leur ordre et joindre les deux cotes. Pour les clichés de Kew protégés par le Crown copyright, l’étude privée et la recherche non commerciale sont permises. La publication sur un site relève des conditions de l’Image Library. [Fac-similé de la brochure](https://haitidoi.com/2012/11/29/hello-world/) · [Conditions de reproduction de Kew](https://www.nationalarchives.gov.uk/terms-and-conditions/copyright/use-of-the-national-archives-materials/)

### Mexique et codex de Huexotzinco

En 1531, les peintres nahuas ont représenté sur huit feuilles les tributs exigés de leur communauté. La Manuscript Division de la Library of Congress les rattache au procès conservé dans la collection Harkness. Le PDF du versement M01 couvre les huit planches. L’inventaire conserve le lien avec les dépositions espagnoles sous **HC-M 2**. [Notice et huit planches](https://www.loc.gov/item/mss47662-2657/) · [Inventaire Harkness, p. 6](https://findingaids.loc.gov/exist_collections/ead3pdf/mss/2014/ms014059.pdf#page=6) · [Copie et manifeste M01](https://github.com/danielfebrero/bibliotheque-imperiale/blob/51db51d995a6d4cbbdfdaf840bfd32379f74be08/fonds/M01-huexotzinco/README.md)

Comparer l’ordre des images au manifeste de la notice et relever sur chaque feuille un bien ou un service identifiable. Conserver le PDF original de diffusion, cet index et la référence au procès. La World Digital Library indique qu’elle ne connaît pas de restriction sur sa collection et demande de vérifier les informations de chaque pièce, d’en créditer la source et d’en respecter le contexte culturel. [Contexte du procès](https://www.loc.gov/static/classroom-materials/huexotzinco-codex/documents/overview.pdf) · [Conditions de la World Digital Library](https://www.loc.gov/collections/world-digital-library/about-this-collection/rights-and-access/)

### Palimpseste d’Archimède

Johan Ludvig Heiberg a identifié en 1906 des traités dans l’écriture effacée du livre de prières, dont *La Méthode* et le *Stomachion*. Le versement F02 contient deux détails de la feuille 172–177, avant et après traitement en fausses couleurs. La banque d’images du projet permet le téléchargement sous **CC BY 3.0**. [Histoire du manuscrit](https://archimedespalimpsest.org/about/history/index.php) · [Banque d’images et licence](https://archimedespalimpsest.org/digital/image-bank.php) · [Deux détails conservés](https://github.com/danielfebrero/bibliotheque-imperiale/blob/51db51d995a6d4cbbdfdaf840bfd32379f74be08/fonds/F02-stomachion/README.md)

Pour contrôler la lecture du *Stomachion*, partir du folio **177r, colonne 2**, comparer les deux rendus et aligner la séquence grecque avec la transcription de Netz, Acerbi et Wilson. Associer à chaque image son folio, son orientation et son traitement. Conserver les acquisitions et les composites dans des fichiers distincts. [Traitement des images](https://archimedespalimpsest.org/about/imaging/processing.php) · [Édition, annexes A et C](https://www.sciamvs.org/files/SCIAMVS_05_067-099_Netz_Acerbi_Wilson.pdf)

### Tombouctou et le calcul astronomique

La Library of Congress décrit sous le numéro **2021667146** un manuscrit de la collection de la bibliothèque commémorative Mamma Haïdara, **WDL 466**. Le texte en arabe traite des calculs astronomiques. Sa fin manque. La branche `versements-complementaires-2026-11-30` conserve sous sa cote F05 un JPEG de WDL 466 diffusé par Wikimedia Commons. Sur `main`, la cote F05 désigne le manuscrit de Voynich, Beinecke MS 408. La branche et le numéro WDL permettent de retrouver le bon document. Le catalogue de la Library of Congress donne accès à d’autres vues, dont la vue 24. [Notice institutionnelle](https://www.loc.gov/item/2021667146/) · [Vue 24 de la séquence](https://www.loc.gov/resource/gdcwdl.wdl_00466/?sp=24) · [Copie F05 et provenance](https://github.com/danielfebrero/bibliotheque-imperiale/blob/5957e251f453ae5dbeed16707890f788f473fc18/fonds/F05-tombouctou-calcul-astronomique/README.md) · [Notice F05 du manuscrit de Voynich](https://github.com/danielfebrero/bibliotheque-imperiale/blob/f7bd6473d1b9ddaa58a57d923399030b8c0600d6/fonds/F05-voynich/README.md)

Identifier le JPEG de WDL 466 dans la séquence en comparant la mise en page et les lignes initiales et finales. Conserver le numéro de vue, le crédit du dépositaire et l’image source, marquée du domaine public sur Commons. Le PDF de 96 vues **WDL 462**, conservé en sept parties sous F06 sur cette branche complémentaire, correspond à un autre traité d’astronomie copié en 1733. Il a sa propre notice. [Droits du JPEG](https://commons.wikimedia.org/wiki/File:On_the_Calculation_of_Numbers_in_the_Science_of_Astronomy_WDL466.jpg) · [Notice WDL 462](https://www.loc.gov/item/2021667561/) · [Sept parties de F06](https://github.com/danielfebrero/bibliotheque-imperiale/blob/5957e251f453ae5dbeed16707890f788f473fc18/fonds/F06-tombouctou-kashf-al-ghummah/README.md)

### Lugano et les empreintes de reliure

À la Biblioteca Salita dei Frati, la cote **BSF 76 Aa 16/F1-4** désigne quatre empreintes de fragments italiens du XIVᵉ siècle, visibles au dos d’un volume imprimé à Lyon en 1588. **F-nlzw** est l’identifiant de Fragmentarium. Sa notice du 28 septembre 2026 décrit un texte encore anonyme. Le manifeste IIIF, qui décrit la vue numérique, porte la marque du domaine public. [Notice et fac-similé](https://fragmentarium.ms/overview/F-nlzw) · [Description de Iacobucci et Luraschi](https://fragmentarium.ms/description/F-nlzw/62270) · [Manifeste et droits de l’image](https://fragmentarium.ms/metadata/iiif/F-nlzw/manifest.json)

Faire transcrire séparément F1 à F3 par deux lecteurs, en indiquant l’orientation et les lettres douteuses. Chercher une suite distinctive dans une édition, puis éprouver la proposition sur une deuxième suite lisible. F4, presque masquée par de la colle et une étiquette, peut rester illisible. Garder la vue entière, les coordonnées des détails et chaque transcription datée. La vue entière et le manifeste IIIF sont désormais conservés sous [D10 · Empreintes de Lugano](fonds/D10-lugano-empreintes/README.md). L’image a été ouverte, sa taille et son empreinte contrôlées. Le texte reste à identifier. Les droits de la description savante se vérifient séparément. [Conditions de Fragmentarium](https://fragmentarium.ms/pages/terms)

### La série de CO₂ entre Maunakea et Mauna Loa

**I01 · Témoins localisés, P18 · OBS-0181.** Les deux produits NOAA permettent d’attribuer les 21 moyennes quotidiennes publiées de juillet 2023. Quatre correspondent à Maunakea (MKO), du 1 au 4, et dix-sept à Mauna Loa (MLO), à partir du 8. Le journal du producteur date la reprise à Mauna Loa du 5 juillet. Le fichier de cette station signale les 5–7 comme journées sans moyenne valide. [Journal NOAA](https://gml.noaa.gov/ccgg/trends/trends_log.html) · [Notice I01 et copies](fonds/I01-mauna-loa/README.md)

Les cinq nouveaux fichiers préservent les deux séries de station et les exports Trends. Les données journalières de la transition, leurs drapeaux et les valeurs mensuelles de part et d’autre ont été examinés. Les journaux instrumentaux restent recherchés. [Série journalière Trends](fonds/I01-mauna-loa/co2_daily_mlo.csv) · [Série MKO](fonds/I01-mauna-loa/co2_mko_surface-insitu_1_ccgg_DailyData.txt)

### Observations de plancton dans l’Atlantique Nord-Ouest

La version 6 du jeu **BCO-DMO 765141** rassemble des observations de phytoplancton et de zooplancton de 1958 à 2022. Le producteur publie le fichier de données et la table de référence des taxons sous **CC BY 4.0**. Le versement du 30 novembre comprend le CSV compressé et la table des taxons. [I03 · Données du plancton](fonds/I03-plancton-cpr/README.md). [Notice, protocole et fichiers](https://www.bco-dmo.org/dataset/765141) · [Copie et inventaire](https://github.com/danielfebrero/bibliotheque-imperiale/blob/51db51d995a6d4cbbdfdaf840bfd32379f74be08/fonds/sauvetage-numerique-2026-11-30/09-plancton/README.md)

Fixer la version par le DOI **10.26008/1912/bco-dmo.765141.6**. Comparer les en-têtes et quelques identifiants de taxons aux tables du producteur, puis l’empreinte du CSV après décompression au relevé de conservation. Garder ensemble données, dictionnaire, méthodes et licence pour permettre une nouvelle analyse écologique. [DOI de la version 6](https://doi.org/10.26008/1912/bco-dmo.765141.6) · [Contrôle du CSV conservé](https://github.com/danielfebrero/bibliotheque-imperiale/blob/51db51d995a6d4cbbdfdaf840bfd32379f74be08/fonds/sauvetage-numerique-2026-11-30/09-plancton/README-atlantique-ouest.md)

### Deux lettres familiales d’Oxyrhynque

**D02 · Témoin localisé et conservé (P10, OBS-0184).** Les Bodleian Libraries conservent le papyrus de Théon **MS. Gr. class. f. 66 (P)**, **P.Oxy. I 119**, **TM 28410**. Les deux faces ont été examinées et copiées en JPEG institutionnels. La salutation de Théon à son père est lisible au recto. Au verso, le début de l’adresse a été repéré avec l’édition. [Recto](fonds/D02-theon/theon-recto.jpg) · [Verso](fonds/D02-theon/theon-verso.jpg) · [Notice et licence](fonds/D02-theon/README.md).

**D04 · Témoin localisé et document recherché (S14, OBS-0185).** Le [frontispice de George Milligan (1910)](fonds/D04-hilarion-alis/milligan-frontispice-10.pdf) montre le recto de **P.Oxy. IV 744**, original conservé à la Thomas Fisher Rare Book Library, **MS. Col. 175, M3 75**. La légende a été lue, la salutation et la date repérées avec l’édition et la page copiée en PDF. Une vue du verso reste recherchée. [Notice D04](fonds/D04-hilarion-alis/README.md).

### Le tableau derrière le diagramme de Nightingale

**G04 et G05 · Témoins localisés (P15, OBS-0186).** Le [tableau de 1858](fonds/G04-nightingale-tableau/README.md) et la [transcription moderne du tableau II de 1859](fonds/G05-nightingale-1859/tableau-ii-1859-stdlib.json) concordent sur 24 mois. Les 96 valeurs d’effectifs et de décès coïncident et les 72 taux ont été recalculés. Pour juillet 1854, la reprise Protovis donne 28 772 personnes, contre 28 722 dans les deux séries contrôlées. Avec 359 décès par maladie, cela donne 149,7 ou 150,0 pour mille annualisés, selon l’effectif. [Notice et rapprochement](fonds/G05-nightingale-1859/README.md).

**Document recherché (S13, OBS-0187).** La légende de la planche de Toronto et un extrait de la page 9 ont été lus. Le fac-similé de l’édition de 1859 (16 pages et trois planches) reste à réunir. L’image du tableau II est signalée à la [vue 21 de l’exemplaire Harvard](https://nrs.lib.harvard.edu/urn-3:hms.count:1177146?n=21), dont l’accès reste à confirmer. La planche NLM et le fichier de données sont conservés sous G05.

### Les huit pages des tables d’éclipses du codex de Dresde

**F03 · Témoins localisés et conservés (P20, OBS-0188).** Les pages [53](fonds/F03-codex-dresde/page-53-hd.jpg) et [54](fonds/F03-codex-dresde/page-54-hd.jpg) du manuscrit **Mscr.Dresd.R.310** ont été examinées et copiées en JPEG institutionnels de 3 874 × 7 649 px. La page 53 montre des figures entre les séries de signes et de nombres. Le motif de la partie inférieure de la page 54 a été repéré avec une étude qui l’identifie à une éclipse solaire. Les glyphes qui l’entourent restent à transcrire. [Notice, sources et empreintes F03](fonds/F03-codex-dresde/README.md).

**F03 · Série complète en JPEG ORIGINAL (P20, OBS-0192).** Les six JPEG du groupe ORIGINAL manquants (pages 51, 52 et 55–58) ont été examinés et copiés intégralement. Ils complètent les pages 53 et 54. On voit la séparation rouge des registres, les nombres en points et barres et des motifs figurés. Les pages 51 à 58 correspondent aux vues 54 à 61 du PDF. [Notice, sources et empreintes F03](fonds/F03-codex-dresde/README.md) · [Index de la numérisation](fonds/F04-dresde-tables-de-venus/index-des-vues-HD.csv).

**P20 · Filiation numérique vérifiée (OBS-0193).** Les PDF de FAMSI et de Wikimedia sont identiques octet pour octet. La notice FAMSI attribue la copie à Linda Schele, qui l’avait reçue de Floyd Lounsbury. Les 74 vues sont des images des feuillets, sans couverture ni page de titre. Les vues PDF 30–37 correspondent visuellement aux pages 51–58 de la numérisation SLUB de l’original. La vue PDF 29 correspond au détail publié pour la planche L de 1880. Les vues PDF 21 et 65 correspondent aux planches XXI et XXXVI de l’exemplaire de 1892 (SLUB, **Lit.var.7.i**). Ces correspondances établissent le contenu, tandis que l’édition de l’exemplaire Schele–Lounsbury attend une preuve matérielle. [Notice FAMSI](https://www.famsi.org/mayawriting/codices/dresden.html) · [Comparaison et empreinte](fonds/F03-codex-dresde/README.md).

**Document recherché.** Retrouver la couverture, la page de titre ou le dossier de numérisation de l’exemplaire Schele–Lounsbury. Faire préciser sa cote et les conditions propres à la conservation et à la rediffusion du PDF. [Règles de publication des images FAMSI](https://www.famsi.org/research/copyright.htm).

### Le premier poème du Shījīng dans deux imprimés

**D03 · Témoins localisés et conservés (P11, OBS-0189).** Les quatre premiers vers de **關雎** ont été lus sur un [imprimé Ming daté de 1568](fonds/D03-shijing/ming-1568-46.pdf) et dans l’[édition de James Legge](fonds/D03-shijing/legge-1871-guan-ju.pdf), datée de 1871 par sa page de titre. Les deux textes donnent 逑. La glose Ming mentionne aussi 仇. Le corpus moderne simplifie 關 et 鳩. La date 1893 inscrite dans la notice Internet Archive est documentée avec la date imprimée. [Notice et empreintes D03](fonds/D03-shijing/README.md).

La double page Ming et la page de titre suivie des pages imprimées 1–4 de Legge ont été copiées sous forme d’extraits PDF. La suite de l’ode sur l’imprimé Ming reste à collationner.

### Les douze vues de la mappemonde de Waldseemüller

**J02 · Témoins localisés et conservés (P19, OBS-0190).** La Library of Congress, Geography and Map Division, conserve l’exemplaire de 1507 **G3200 1507 .W3**, **LCCN 2003626426**. Les douze vues numérotées du recto ont été examinées et reliées à leur position sur l’assemblage. Le nom **AMERICA** se lit sur la vue 3, en bas à gauche. Le [PDF institutionnel](fonds/J02-waldseemuller-1507/analyzing-maps-loc.pdf) et l’[index des douze vues](fonds/J02-waldseemuller-1507/index-des-douze-feuilles.csv) complètent l’assemblage conservé.

**Document recherché.** Le catalogue atteste deux cachets au dos de la feuille supérieure gauche. Une photographie consultable de ce verso reste à confirmer. [Notice, sources et empreintes J02](fonds/J02-waldseemuller-1507/README.md).

### La lettre d’Heqanakht à Mérisou

**D11 · Témoin localisé.** Le papyrus 22.3.516 du Met, vers 1961–1917 av. J.-C., relie une location de terres à Perhaa aux rations d’un employé. La traduction publiée donne à Nakht un sac d’orge pour le mois et un demi-sac à ses dépendants au premier jour du mois. Les colonnes et les lacunes ont été examinées sur les deux faces. Les quatre vues en définition originale et la notice du musée sont conservées. [Fac-similés et provenance](fonds/D11-heqanakht-lettre-i/README.md) · [Notice du Met](https://www.metmuseum.org/art/collection/search/545445)

**D13 · Témoin localisé et conservé.** Les six fragments 22.3.523a–f du Met ont été examinés sur les trois JPEG institutionnels. Deux vues portent une échelle. La description du musée donne des mentions de grain et de comptabilité. Le hiératique reste à collationner. [Fac-similés et provenance](fonds/D13-heqanakht-fragments/README.md) · [Notice du Met](https://www.metmuseum.org/art/collection/search/545452)

### L’éclat solaire du 1er septembre 1859

| Cote et témoin localisé | Ce qui a été lu | Copie conservée |
| --- | --- | --- |
| [B07 · Marie-Antoinette à Fersen](fonds/B07-marie-antoinette-fersen/README.md) | Montage du CRC, cinq lignes de la lettre du 4 janvier 1792. |
| [I04 · Carrington](fonds/I04-carrington-soleil-1859/README.md) | P. 13–15. Il fait bouger l’image pour tester une fuite de lumière et note la disparition des plages blanches à 11 h 23, heure de Greenwich. | Trois pages en privé. Reproduction USGS du dessin en accès public. |
| [I05 · Hodgson](fonds/I05-hodgson-soleil-1859/README.md) | P. 15–16. À Highgate, il estime la durée à cinq minutes et l’extinction vers 11 h 25. Son agrandissement est mentionné en note. | Deux pages en privé. Le dessin exposé reste recherché sous P46. |
| [I06 · Kew et Greenwich](fonds/I06-kew-greenwich-1859/README.md) | En-têtes et lignes du 1er septembre. À 11 h 20, H vaut 17 265,3 nT à Kew et 17 357,4 nT à Greenwich. | Les six fichiers de l’édition numérique v1.0 de 2023 sont conservés avec leurs empreintes. |

Les deux heures d’extinction restent attribuées à leurs observateurs. Les données géomagnétiques sont une reconstruction publiée en 2023 à partir des tracés historiques. [Carrington](https://doi.org/10.1093/mnras/20.1.13) · [Hodgson](https://doi.org/10.1093/mnras/20.1.15a) · [Édition des mesures](https://doi.org/10.5285/c03ec758-d74d-4267-97fe-1be409f4c366)

## Œuvres attestées dont un exemplaire reste recherché

### Abbon de Fleury et le commentaire sur les Évangiles

Le catalogue de l’abbaye de Ramsey, au milieu du XIVᵉ siècle, mentionne le *Liber Abbonis super quaedam euangelia*. À Oxford, **Bodleian Library, MS. Lat. misc. c. 75, fol. 155ra**, une addition à la *Vie d’Abbon* décrit le commentaire. James Drysdale Miller donne le commentaire pour perdu et renvoie à l’édition du catalogue, p. 349 et 370. L’étude est ouverte en ligne. À la Weston Library, les collections spéciales demandent une carte de lecteur habilitée, normalement de groupe A. [Étude et notes 24–25](https://doi.org/10.1017/ean.2024.7) · [Accès aux collections de la Bodleian](https://www.bodleian.ox.ac.uk/collections-and-resources/special-collections/using)

Chercher sous *Abbo*, *Abbonis*, *euangelia* et *evangelia*, y compris parmi les commentaires anonymes de provenance Ramsey. Un candidat doit fournir une cote, un folio et un passage d’exégèse lisible. Éprouver l’attribution contre d’autres commentaires, recueillir une lecture indépendante et consigner les catalogues dépouillés avec leurs résultats négatifs. Le folio 155ra reste la preuve de la mention médiévale. [Catalogue des manuscrits médiévaux d’Oxford](https://libguides.bodleian.ox.ac.uk/medieval-sc/mmol)

### Samuel Paterson et la brochure de 1769

L’édition londonienne d’*An Appeal to the Candid and Spirited Authors of the Critical Review*, signée **Coriat Junior**, porte l’identifiant **ESTC T189720**. L’étude déposée à la NTNU signale un seul exemplaire, à Glasgow, jugé trop fragile pour la numérisation en novembre 2021 puis déclaré manquant après son retour au service. Son emplacement actuel demande confirmation auprès des Archives & Special Collections. La notice et l’étude sont accessibles en ligne. La salle de Glasgow reçoit sur rendez-vous. [Bibliographie et identifiant ESTC](https://www.grubstreetproject.net/publications/T189720/) · [Étude sur l’exemplaire manquant, p. 1–2](https://ntnuopen.ntnu.no/ntnu-xmlui/bitstream/handle/11250/3052650/Notes%2Bon%2BPaterson%27s%2Bpamphlet%2Bpre-publication%2Bversion.pdf?sequence=1) · [Service de Glasgow](https://www.gla.ac.uk/myglasgow/archivespecialcollections/contact/)

Pour authentifier un exemplaire retrouvé, comparer la page de titre, l’adresse de Johnson et Payne, les 46 pages numérotées suivies de deux pages non numérotées et le feuillet publicitaire final. Confronter ensuite un passage aux citations de 1769. Une réponse datée de Glasgow peut établir la localisation actuelle. Une photographie autorisée ou une description matérielle permettra de contrôler l’identité. En attendant, conserver le signalement, la notice et les citations paginées. Le service de conservation décidera des possibilités de prise de vue.

### Les six cartes des clarisses d’Annecy et le dessin de Hodgson

**J03 · Imprimé localisé. P45 · Recueil de 1788 recherché.** J. Mercier décrit six cartes coloriées aux p. 67–68 de son étude de 1881. À la p. 97, son tableau identifie le nº 2902 d’Annecy-le-Vieux comme le « Pré aux Barattes ». Le volume numérisé de 637 vues a été copié en entier en privé. La cote actuelle et la survie des six cartes restent à établir. [J03 · édition et lecture](fonds/J03-mercier-clarisses-annecy/README.md) · [P45 · fonds à comparer](catalogue/recherches/clarisses-annecy.md)

**P46 · Dessin recherché.** L’article de Hodgson, p. 16, atteste que son agrandissement de l’éclat solaire a été exposé le 11 novembre 1859. La note éditoriale le situait alors dans les locaux de la Royal Astronomical Society. Chercher une cote de dessin dans les archives de la séance et distinguer l’agrandissement du croquis initial. [Témoignage conservé en I05](fonds/I05-hodgson-soleil-1859/README.md)

**P46 · Registres localisés sur catalogue (OBS-0191).** Le catalogue de la Royal Astronomical Society localise les procès-verbaux des séances ordinaires de mars 1842 à mars 1865 (**RAS Papers 7, vol. 3**) et le registre des articles soumis d’avril 1859 à mars 1877 (**RAS Papers 16, vol. 4**). Les dates couvrent la séance du 11 novembre 1859. Les notices ont été lues. L’entrée de séance, un éventuel dépôt ou retour du dessin et la survie du dessin restent à établir. [Catalogue des RAS Papers](https://ras.ac.uk/library/about-the-library/papers-1)

## Témoin dont l’existence reste incertaine

**Un exemplaire indépendant qui conserverait la fin de WDL 466.** La lacune décrite à Tombouctou justifie la recherche. Elle laisse ouverte l’existence d’un deuxième témoin. Partir du catalogue de la bibliothèque Mamma Haïdara dans la salle de lecture HMML, relever le titre arabe transcrit pour WDL 466 (*كتاب حساب النيم وهو فى علم النجوم*) et comparer les premiers mots des manuscrits candidats. Les métadonnées de la salle se réutilisent sous CC BY 4.0. Pour les images de cette collection, suivre les conditions d’autorisation de HMML. [Titre arabe et provenance de WDL 466](https://commons.wikimedia.org/wiki/File:On_the_Calculation_of_Numbers_in_the_Science_of_Astronomy_WDL466.jpg) · [Catalogue du fonds malien](https://hmml.org/collections/repositories/mali/mamma-haidara-library/) · [Accès et réutilisation HMML](https://www.vhmml.org/terms)

Pour retenir un candidat, relever une cote distincte et un passage qui recouvre les dernières lignes lisibles de WDL 466 puis se poursuit au-delà. Faire comparer le raccord et les variantes par un second lecteur. Conserver les cotes, les transcriptions autorisées et l’argument d’identification, y compris si le rapprochement échoue.

**P47 · Le compte rendu de Perhaa a-t-il été rédigé ?** Au verso de D11, Heqanakht réclame un état écrit des créances recouvrées. Sa demande est lisible en traduction. La réponse éventuelle demeure hypothétique. Les six fragments 22.3.523a–f sont localisés et leurs trois vues conservées sous [D13](fonds/D13-heqanakht-fragments/README.md). Le lien avec une éventuelle réponse reste à démontrer par la comparaison des noms, quantités et formulations. [Lettre I du Met](https://www.metmuseum.org/art/collection/search/545445) · [Fragments comptables](https://www.metmuseum.org/art/collection/search/545452)

## Registre des pistes secondaires

| Piste et état | Où chercher et comment vérifier | Trace à conserver |
| --- | --- | --- |
| **Dépositions de Huexotzinco** · Dossier attesté. Valeur historique majeure, risque de dissociation. | Inventaire public Harkness, **HC-M 2**. Sur le microfilm 12 542, comparer la bobine 1:1, document I (procès, 1531–1532), à 2:1, document I (peintures seules). La salle donne accès au microfilm sur demande préalable. [Inventaire, p. 6](https://findingaids.loc.gov/exist_collections/ead3pdf/mss/2014/ms014059.pdf#page=6) | Tableau planche, folio et déposition avec la référence du microfilm. Joindre les reproductions selon les conditions de fourniture. |
| **Feuille 172–177 du Stomachion** · Images publiées, ensemble d’acquisitions à inventorier. Valeur scientifique majeure, risque de confusion des traitements. | L’annexe C de l’édition reproduit des images améliorées. Rapprocher orientation, folio et colonne des identifiants de la banque d’images, accessible sous CC BY 3.0. [Édition](https://www.sciamvs.org/files/SCIAMVS_05_067-099_Netz_Acerbi_Wilson.pdf) · [Banque d’images](https://archimedespalimpsest.org/digital/image-bank.php) | Inventaire par face et par type de prise de vue, fichier de meilleure résolution autorisée et crédit du projet. |
| **Citations de Paterson en 1769** · Extraits attestés dans deux comptes rendus. Valeur historique forte, risque de prendre un extrait pour le texte intégral. | L’étude en accès libre renvoie au *Monthly Review*, vol. 40, p. 166–167, et au *Critical Review*, vol. 28, p. 387–388. Vérifier chaque passage sur la page du périodique avant de l’attribuer à Paterson. [Étude, notes 8 et 11](https://hdl.handle.net/11250/3052650) | Deux transcriptions avec auteur de la citation, date, page et coupures. Ajouter le lien ou l’image selon les droits de la reproduction. |
| **Te Tiriti o Waitangi** · Neuf feuilles localisées. Index des signatures à rapprocher des images. Valeur historique majeure, risque de perte de contexte. | Archives New Zealand propose les neuf images en haute résolution. Comparer le nom de la feuille, la langue et l’emplacement des signatures au descriptif officiel. [Feuilles et conditions culturelles de réutilisation](https://www.archives.govt.nz/discover-our-stories/the-treaty-of-waitangi/the-sheets-and-signatures-of-te-tiriti-o-waitangi) | Garder les vues entières et la concordance. Les consignes demandent une présentation contextualisée et proscrivent l’emploi décoratif des signatures māories. [Inventaire des neuf copies](https://github.com/danielfebrero/bibliotheque-imperiale/blob/51db51d995a6d4cbbdfdaf840bfd32379f74be08/fonds/A03-waitangi/README.md) |
| **Corpus oral kusunda du Népal** · Trois lexiques conservés, huit vidéos de terrain signalées à accès restreint. Valeur linguistique majeure, risque matériel indéterminé. | Sur Zenodo, distinguer le DOI des lexiques de celui des vidéos. Vérifier dates, locutrices, version et inventaire. L’accès aux vidéos passe par les déposants. La demande précise comment les travaux bénéficieront à la communauté kusunda. [Lexiques](https://zenodo.org/records/3377537) · [Notice des huit vidéos](https://zenodo.org/records/3380777) | Conserver les notices, l’inventaire et les conditions avec les lexiques. [K02 · Trois lexiques conservés](fonds/K02-lexiques-kusunda/README.md) · [P27 · Notice des vidéos](catalogue/recherches/kusunda.md). Pour les vidéos, inscrire l’étendue exacte de toute autorisation avant une copie. [État des fichiers conservés](https://github.com/danielfebrero/bibliotheque-imperiale/blob/51db51d995a6d4cbbdfdaf840bfd32379f74be08/fonds/sauvetage-numerique-2026-11-30/03-kusunda/README-lexiques.md) |
| **P45 · Clarisses d’Annecy** · Recueil recherché. Valeur historique forte, risque de dispersion. | Partir du nº 2902, Pré aux Barattes, et des variantes du nom du géomètre dans l’imprimé. [Fonds et méthode](catalogue/recherches/clarisses-annecy.md) | [Édition de 1881, J03](fonds/J03-mercier-clarisses-annecy/README.md), p. 67–68 et 97. |
| **P46 · Diagramme de Hodgson** · Dessin exposé en 1859, localisation actuelle inconnue. | Consulter l’entrée du 11 novembre 1859 dans RAS Papers 7, vol. 3, puis le registre RAS Papers 16, vol. 4. [Catalogue RAS](https://ras.ac.uk/library/about-the-library/papers-1) | Relever le folio, puis toute mention de dépôt ou de restitution. [I05](fonds/I05-hodgson-soleil-1859/README.md) |
| **P47 · Compte rendu de Perhaa** · Existence incertaine. | Contrôler les mentions de personnes et de créances dans les fragments du même dépôt. [22.3.523a–f](https://www.metmuseum.org/art/collection/search/545452) | Conserver la distinction entre la demande au verso du papyrus et un éventuel document en réponse. [D11](fonds/D11-heqanakht-lettre-i/README.md) |

### Le dossier du procès Mabo

**P39 · Pièces localisées sur inventaire.** Le fonds **MS 9518** de la National Library of Australia signale le *Plaintiffs’ statement of Facts* au [volume 1](https://nla.gov.au/nla.obj-224077217/findingaid#nla-obj-224077351) et les actes de procédure de 1982–1987 au [volume 9](https://nla.gov.au/nla.obj-224077217/findingaid#nla-obj-224077593). Son catalogue d’exposition atteste un *Statement of Claim* daté de 1982. L’exemplaire déposé et la version exposée restent à apparier. Les [cartes du volume 13, item 1x](https://nla.gov.au/nla.obj-224077217/findingaid#nla-obj-224079994) ont une référence propre.

Le guide **GRAHAM_T001** de l’AIATSIS décrit une séquence où Eddie Koiki Mabo montre une carte à un avocat des demandeurs à **00:00:21**, cote **DAC0000256_0003 / DPM0000256_0003**. Les deux inventaires et la notice d’exposition ont été examinés. Les pièces et les images restent à consulter. [Guide AIATSIS, p. 13](https://aiatsis.gov.au/sites/default/files/catalogue_resources/graham_t001_land_bilong_islanders.pdf#page=13) · [Fiche de recherche et OBS-0182](catalogue/recherches/mabo.md)

## Copies reclassées sur main · 1er décembre 2026

Ces douze notices décrivent des témoins localisés. C11, D09, I03, K02 et M08 reçoivent une cote pour des fichiers conservés depuis le 30 novembre. Les six textes L01 à L06 et la planche P22 gardent leurs cotes. Les dates, les crédits et les conditions de réutilisation figurent dans chaque notice.

| Cote | Témoin et référence | Ce qui a été lu ou vérifié | Copie conservée |
| --- | --- | --- | --- |
| [C11](fonds/C11-able-archer/README.md) | Rapport *The Soviet “War Scare”* · NARA, ISCAP 2013-015, document 1 | Titre, auteur et marques de déclassification relevés au début du fac-similé. | PDF public de 109 vues avec ses caviardages. |
| [D09](fonds/D09-herculanum-pherc-172/README.md) | Papyrus d’Herculanum · Bodleian Library, PHerc. 172 | Notice et manifeste des segments consultés. La lecture du texte reste partielle. | Deux rendus et 53 JPEG de détection d’encre dans un ZIP réassemblé. Les tomographies restent à la source. |
| [I03](fonds/I03-plancton-cpr/README.md) | Plancton · Marine Biological Association, DASSH et BCO-DMO 765141 v6 | En-têtes et effectifs contrôlés pour les archives DASSH. En-tête et empreinte du CSV d’abondance contrôlés après décompression. | Deux ZIP Darwin Core, un CSV sous gzip et sa table de taxons. |
| [K02](fonds/K02-lexiques-kusunda/README.md) | Lexiques kusunda · Aaley et Bodt, Zenodo 3377537 | Intitulés et premières entrées des trois listes lus. Les deux ZIP audio sont conservés en privé sous S08. Leurs entrées ont été vérifiées, sans écoute intégrale. | Trois PDF de 10, 10 et 21 pages, également conservés en privé sous forme chiffrée. Les huit vidéos du dépôt 3380777 ont une notice publique en P27. |
| [L01](fonds/L01-kant-droit-et-paix/README.md) | Kant · édition française de 1837, Ladrange, Google Books GkVfAAAAcAAJ | Avis de numérisation lu. La notice repère la table à la page imprimée 465. | Fac-similé de 491 vues. |
| [L02](fonds/L02-charte-nations-unies/README.md) | Charte des Nations Unies et Statut de la CIJ · copie certifiée de 1945 | Page de titre et début du préambule lus. | PDF de 54 vues, signatures comprises. |
| [L03](fonds/L03-declaration-universelle/README.md) | Déclaration universelle des droits de l’homme · A/RES/217(III)[A] | Titre et début du préambule français lus. | PDF français de huit pages comprenant les trente articles. |
| [L04](fonds/L04-principes-nuremberg/README.md) | Principes de Nuremberg · Commission du droit international, A/1316 | Page de titre lue. La notice situe les sept principes aux pages imprimées 12 à 16. | Rapport français de 1950, 30 vues. |
| [L05](fonds/L05-traite-espace/README.md) | Traité sur l’espace · Recueil des traités des Nations Unies, vol. 610, nº 8843 | Intitulé et numéro du traité relevés sur le fac-similé. | PDF anglais de 64 vues, pages de signatures comprises. |
| [L06](fonds/L06-relations-amicales/README.md) | Relations amicales entre les États · A/RES/2625(XXV) | Sommaire de l’extrait et entrée de la résolution lus. | Quatre vues des pages 121 à 124 des Documents officiels. |
| [M08](fonds/M08-arret-fontaine/README.md) | Arrêt *Canada c. Fontaine* · Cour suprême du Canada, 2017 CSC 47 | Intitulé bilingue et référence lus. Les dossiers individuels restent recherchés sous P25. | PDF public du jugement, 45 pages. |
| [P22](fonds/P22-herbier-darwin/README.md) | Planche de Darwin · Royal Botanic Gardens, Kew, K000471355 · GBIF 912393571 | Notice d’herbier consultée. Le jour exact de récolte reste à vérifier. | Photographie réassemblée et contrôlée, aperçu JPEG et notice GBIF. |

Les [vingt fiches de recherche](catalogue/recherches/README.md) indiquent les pièces qui restent recherchées, les exemplaires connus chez un dépositaire et les lectures limitées à un catalogue. Pour **K02**, le champ de licence de Zenodo indique **CC BY-NC-ND 4.0** et le descriptif des auteurs indique **CC BY-NC-SA 4.0**. La notice conserve les deux mentions pour les mêmes trois PDF. [Notice source de K02](https://zenodo.org/records/3377537#rights)

### Correspondance des cotes de collecte

Les quatre notices ci-dessous ont changé de cote entre leur commit de collecte sur la branche `vibe/tour-05-8902af` et leur intégration à `main`. La référence du dépositaire permet de distinguer les deux pièces qui ont porté la même cote.

| Cote dans le commit d’origine | Même pièce sur main | Autre pièce portant la cote d’origine sur main |
| --- | --- | --- |
| [C05 · 3f1cce4](https://github.com/danielfebrero/bibliotheque-imperiale/commit/3f1cce4d0db917886a2a2553e1ae3a7cdbb32edd) | [C10](fonds/C10-excomm-16-10-1962/README.md) · ExComm · US Department of State, FRUS 1961–1963, XI, doc. 18 | [C05](fonds/C05-tchernobyl-offre-assistance/README.md) · Télégramme sur Tchernobyl · US Department of State, FRUS 1981–1988, V, doc. 221 |
| [D05 · e6bb75b](https://github.com/danielfebrero/bibliotheque-imperiale/commit/e6bb75b7a876d8ab3f0c9674e5e569862fe7674a) | [D08](fonds/D08-logia-oxyrhynque/README.md) · Logia d’Oxyrhynque · DCLP, P.Oxy. I 1, TM 62838 | [D05](fonds/D05-oxyrhynchus-papyri-IV-1904/README.md) · Édition des Papyri, partie IV · University of California Libraries / Internet Archive, oxyrhynchuspapyr04gren |
| [F04 · 4234bca](https://github.com/danielfebrero/bibliotheque-imperiale/commit/4234bca4118a237ca5aebcd0d20d63d480edcfd6) | [F05](fonds/F05-voynich/README.md) · Voynich · Yale, Beinecke MS 408 | [F04](fonds/F04-dresde-tables-de-venus/README.md) · Tables de Vénus · SLUB Dresden, Mscr.Dresd.R.310, p. 24 et 46–50 |
| [M06 · 7ebb6d2](https://github.com/danielfebrero/bibliotheque-imperiale/commit/7ebb6d280e3361a996045088bde4926a33c4bbfb) | [M07](fonds/M07-cherokee-phoenix-1828-03-06/README.md) · Cherokee Phoenix du 6 mars 1828 · Georgia State University, LCCN sn83020866, vol. I, nº 3 | [M06](fonds/M06-cherokee-phoenix-1828-02-28/README.md) · Numéro du 28 février · Digital Library of Georgia, LCCN sn83020866, vol. I, nº 2 |

## Douze sources à accès encadré

Le [lot J04](fonds/J04-douze-sources-a-acces-encadre/README.md) rejoint le fonds principal, qui compte 80 cotes. La [collecte initiale sur la branche collecte-douze-documents-20261201](https://github.com/danielfebrero/bibliotheque-imperiale/tree/2d96d20f24ba9f1649785828899f75ac7d5da168/fonds/J04-douze-sources-a-acces-encadre) est complétée par douze documents dont les octets et la provenance sont vérifiés. La copie personnelle chiffrée conserve notamment la page du dossier de candidature portant les deux dessins de Le Corbusier.

| Entrée et pièce recherchée | Témoin localisé, étendue de la copie et recherche restante | Lecture et statut de la pièce recherchée |
| --- | --- | --- |
| [01 · Canada, dossiers individuels du Processus d’évaluation indépendant des pensionnats](fonds/M08-arret-fontaine/cour-supreme-canada-2017-csc-47.pdf) | Jugement Fontaine conservé en M08. Rapport final public de 116 pages dans l’exemplaire personnel. | Dossiers individuels recherchés (P25). Intitulé du jugement bilingue lu en première page, Cour suprême du Canada, 2017 CSC 47. |
| [02 · Tombouctou, acte d’affranchissement d’une femme, 1726, WDL 9672](fonds/J04-douze-sources-a-acces-encadre/02-tombouctou-WDL9672.pdf) | Fac-similé WDL 9672 de deux vues versé dans main. Taille et SHA-256 concordants avec le téléchargement de référence. | Acte localisé, bibliothèque Mamma Haidara, notice LOC 2021667260 (P08). Deux pages-images contrôlées, sans transcription. |
| [03 · Marseille, dessins FLC 25367 et FLC 26294 de l’Unité d’habitation](fonds/J04-douze-sources-a-acces-encadre/03-Cite-radieuse-arrete-34-et-plan.pdf) | La notice signale la copie personnelle chiffrée de la page reproduisant FLC 25367 et FLC 26294. Arrêté de classement et plan cadastral versés. | Reproductions localisées à la page PDF 147 du dossier de candidature. Cotes et sujets lus dans le relevé des cotes FLC, titre de l’arrêté lu en première page. |
| [04 · États-Unis, étude intégrale du Sénat sur la détention et les interrogatoires de la CIA](fonds/J04-douze-sources-a-acces-encadre/README.md) | Édition publique S. Rept. 113-288 conservée en transcription et en PDF intégral de 712 pages réassemblable. | Étude intégrale recherchée. Page de titre du rapport public lue, 11 fragments du PDF contrôlés après assemblage. |
| [05 · Chili, dépositions individuelles de la commission Valech I](fonds/J04-douze-sources-a-acces-encadre/05-chili-Valech-I-statistiques.csv) | Statistiques agrégées versées. Rapport Valech I de 537 pages localisé à l’INDH, dont la page 3 précise les droits. | Dépositions recherchées (P35). Trois lignes du relevé lues, soit 27 255 personnes reconnues. |
| [06 · Katyń, décision russe du 21 septembre 2004 clôturant l’enquête nº 159](fonds/J04-douze-sources-a-acces-encadre/06-Katyn-CEDH-Janowiec-fr.pdf) | Arrêt Janowiec conservé en anglais et dans son PDF français de 92 pages. La décision russe de 2004 est citée aux paragraphes 45 et 46. | Décision russe recherchée. Les paragraphes 45 et 46 de l’arrêt français ont été lus, page PDF 12. |
| [07 · Anne Frank, manuscrits et édition critique française](fonds/J04-douze-sources-a-acces-encadre/07-Anne-Frank-arret-CJUE-C-788-24-fr.txt) | Notice BnF de l’édition de 1989, arrêt C-788/24 et communiqué de la CJUE versés. | Manuscrits et texte de l’édition française recherchés pour la collection. Référence BnF FRBNF35032224, en-tête de l’arrêt et première page du communiqué lus. |
| [08 · Lyon, enregistrement audiovisuel du procès Klaus Barbie, 1987](fonds/J04-douze-sources-a-acces-encadre/08-Proces-Barbie-arrete-ouverture-2017.txt) | Arrêt de cassation et articles de l’arrêté d’ouverture des archives versés. Un coffret intégral du procès est signalé par le ministère de la Justice. | Enregistrement recherché pour la collection. Référence du pourvoi 87-84.240 et articles 1 et 2 de l’arrêté lus. |
| [09 · Hiroshima, dessin de Tasaka, cote GE02-14](fonds/J04-douze-sources-a-acces-encadre/09-Hiroshima-Kikuchi-1945-10-06.jpg) | Photographie de Shunkichi Kikuchi du 6 octobre 1945 versée. Dessin GE02-14 localisé dans la base du musée. | Dessin localisé au Hiroshima Peace Memorial Museum. Notice de Tasaka lue. Le JPEG copié, de 400 × 274 pixels, reproduit la photographie de Kikuchi. |
| [10 · AF447, enregistrement sonore du poste de pilotage](fonds/J04-douze-sources-a-acces-encadre/10-AF447-BEA-annexe-1-transcription-CVR.pdf) | Transcription du CVR et chronologie FDR versées. Rapport AF447 de 229 pages dans l’exemplaire personnel. | Audio recherché. Première page de chaque annexe lue. La transcription couvre les paroles intelligibles selon le BEA. |
| [11 · BnF, captures du web français après les attentats de Paris en 2015](fonds/J04-douze-sources-a-acces-encadre/11-BnF-collecte-web-depot-legal-2011-2025.zip) | Jeu de données ouvert des URL de départ du dépôt légal versé, avec son extrait problématisé. Les captures restent à vérifier en salle. | Existence des deux captures dans la collecte d’urgence incertaine. Les deux lignes du relevé ont été lues et la liste des fichiers du ZIP consultée. |
| [12 · États-Unis, feuilles nominatives du recensement de 1960](fonds/J04-douze-sources-a-acces-encadre/README.md) | Questionnaire vierge de 16 pages et volume de résultats agrégés de 119 pages versés en fragments vérifiés. | Feuilles nominatives recherchées. En-tête du formulaire et total national du tableau lus. Les deux PDF complets ont été reconstitués. |

Le fac-similé WDL 9672 de la bibliothèque Mamma Haidara (Library of Congress, 2021667260) compte 1 263 972 octets. Son SHA-256 recalculé est `48b71c73631a61d6f506be7eafb462081a65e98f1588beca9ce30942d8f95302`. [Relevé de la collecte initiale](catalogue/integrite-J04.csv) · [Bordereau du versement](fonds/J04-douze-sources-a-acces-encadre/integrite.csv)

## Preuves de découverte et conservation des copies

Au 1er janvier 2027, le [registre des copies](catalogue/copies-locales.csv) compte **91 cotes** sur `main`. Les trois vues de D13 s’ajoutent aux copies publiques. La feuille de légendes et les deux planches mesurées de M10 sont conservées. Les cinq PDF de M09 forment un seul dossier comparatif de 42 466 375 octets de fac-similés.

Au 17 décembre 2026, 88 cotes de `main` ont une copie documentaire dans la version décrite, publique ou vérifiée en collection personnelle. Les entrées D11, I04, I05, I06 et J03 avaient porté le total de 69 à 74. Le versement des contributions N01 à N05 y ajoute cinq cotes et sept fichiers originaux. J04 avait porté ce total à 80. H04, H05, D12, H06, I07, B07, I08 et H07 complètent cet état. Les trois PDF réassemblés de J04 avaient porté à 19 le nombre d’objets documentaires vérifiés après concaténation. Sur la branche complémentaire, les trois PDF réassemblés et la vue conservée de WDL 466 concordent avec les quatre notices. Une vue, un extrait et une édition critique gardent leur portée propre. [État par cote](catalogue/copies-locales.csv) · [Empreintes des originaux fractionnés](catalogue/reassemblages.csv)

Les deux JPEG de la copie d’étude de la dépêche de Perwich (B06, The National Archives, SP 78/129, f. 180r) ont été ouverts et comparés aux deux empreintes publiées. Leur exemplaire de conservation est chiffré dans l’espace privé. [Notice de B06](fonds/B06-perwich-paris-1670/README.md)

**Pour déclarer un texte retrouvé**, réunir une source antérieure qui le donnait pour perdu, une cote contrôlable, le folio ou la page, un passage discriminant et une comparaison datée avec les éditions et identifications déjà publiées. Faire relire l’attribution sur la même pièce. Une simple mention de titre établit une piste. Une identification savante antérieure permet de nommer la personne et la date de la redécouverte.

**Contrôle du 1er décembre 2026.** Les SHA-256 recalculés sur les fichiers du dépôt concordent avec les notices pour les deux JPEG du *Stomachion* (83 164 et 166 805 octets) et pour le JPEG de WDL 466 (309 898 octets). Ce contrôle établit l’intégrité de ces trois copies par rapport aux empreintes publiées. L’attribution des œuvres repose sur les cotes et les comparaisons documentaires des fiches. [Empreintes du Stomachion](https://github.com/danielfebrero/bibliotheque-imperiale/blob/51db51d995a6d4cbbdfdaf840bfd32379f74be08/fonds/F02-stomachion/README.md) · [Empreinte de WDL 466](https://github.com/danielfebrero/bibliotheque-imperiale/blob/5957e251f453ae5dbeed16707890f788f473fc18/fonds/F05-tombouctou-calcul-astronomique/README.md)

**Correspondance des cotes F05 et H03.** Sur `main`, F05 désigne le manuscrit de Voynich conservé à Yale (Beinecke MS 408, 213 vues) et H03 le texte *Host Software* du RFC Editor (RFC 1). Sur `versements-complementaires-2026-11-30`, F05 désigne la vue du manuscrit astronomique de la bibliothèque Mamma Haïdara (Library of Congress, WDL 466) et H03 le carnet Delilah de Turing et Bayley (King’s College, Cambridge, AMT/H/1/1). Ces quatre témoins sont localisés. La fin de WDL 466 reste recherchée. [Relevé de provenance sur main](https://github.com/danielfebrero/bibliotheque-imperiale/blob/7c5fb7db6f03e93d751001f1f2a814841b16a7d5/Nomenclature-T08.md) · [Nomenclature complémentaire](https://github.com/danielfebrero/bibliotheque-imperiale/blob/5957e251f453ae5dbeed16707890f788f473fc18/Nomenclature-Complements-2026-11-30.md)

**Étendue du contrôle des compléments.** La lecture a porté sur les quatre notices de la branche complémentaire. Le JPEG WDL 466 a été vérifié. Les fragments de trois PDF ont été réassemblés pour comparer leurs SHA-256 aux valeurs des notices. Il s’agit du traité de Tombouctou WDL 462 (F06, 96 vues), du rapport sanitaire de 1858 (G06, Wellcome b22348761, 40 vues et une page de crédit) et du carnet Delilah (H03, 47 pages). Le manifeste IIIF de G06 a également été vérifié. [WDL 462](https://github.com/danielfebrero/bibliotheque-imperiale/blob/5957e251f453ae5dbeed16707890f788f473fc18/fonds/F06-tombouctou-kashf-al-ghummah/README.md) · [Rapport sanitaire](https://github.com/danielfebrero/bibliotheque-imperiale/blob/5957e251f453ae5dbeed16707890f788f473fc18/fonds/G06-rapport-sanitaire-1858/README.md) · [Carnet Delilah](https://github.com/danielfebrero/bibliotheque-imperiale/blob/5957e251f453ae5dbeed16707890f788f473fc18/fonds/H03-turing-delilah/README.md)

Pour chaque nouvelle copie autorisée, conserver le fichier tel que fourni, un manifeste daté et les conditions de réutilisation. Y inscrire le dépositaire, la cote, l’URL pérenne, le nombre de vues ou de fichiers, les lacunes, le format, la taille et le SHA-256. Garder les transcriptions ou images retraitées à part. Répartir au moins deux copies sur des sites distincts, contrôler périodiquement leurs empreintes et tester une restauration. [Référentiel de préservation numérique de la NDSA](https://www.ndsa.org/publications/levels-of-digital-preservation/)

**Entrée à ajouter à chaque exploration** — Date · pièce ou fonds · cote et lien · statut précédent · preuve observée ou recherche sans résultat · pages ou contenu réellement lus · fondement de la copie et droits de diffusion · version et étendue conservées · destination personnelle ou publique · état du chiffrement et empreinte du fichier · nouveau statut · référence du versement GitHub · prochaine vérification.
