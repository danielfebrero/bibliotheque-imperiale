# F03 · Codex maya de Dresde

Manuscrit maya yucatèque du postclassique tardif, daté vers 1300–1521 par la SLUB. Cote `Mscr.Dresd.R.310`. Les 39 feuillets d’écorce pliés en accordéon portent des calendriers rituels et des tables astronomiques. La SLUB documente une provenance en contexte colonial et un achat à Vienne en 1739.

Le PDF est celui que la SLUB diffuse pour l’ensemble du manuscrit. Ses 78 images font chacune 1 000 × 2 024 px. Le [tableau des vues](ordre-des-vues.csv) garde l’ordre fourni par la bibliothèque, les libellés de pagination et les quatre vues repérées `[0]`. Le [manifeste IIIF](manifest-iiif.json) et la [notice METS](notice-mets.xml) sont conservés tels que diffusés. La notice METS répertorie aussi les JPEG de définition supérieure. Les huit pages des tables d’éclipses sont conservées ci-dessous. Les six pages de Vénus sont sous [F04](../F04-dresde-tables-de-venus/README.md).

## Reconstituer et vérifier

Les 8 fragments suivent l’ordre numérique du fichier source. Depuis ce dossier  après vérification des fragments avec `sha256sum -c SHA256SUMS` :

```sh
cat Codex-Dresdensis-SLUB.pdf.part-* > Codex-Dresdensis-SLUB.pdf
printf '%s  %s\n' 'ca18310851384f7ac03a765f2f3e797c6fcd9e4a5190ea100fd318a8e63317d9' 'Codex-Dresdensis-SLUB.pdf' | sha256sum -c -
```

Le fichier reconstitué contient 33 180 614 octets.

## Provenance et droits

Crédit : Sächsische Landesbibliothek – Staats- und Universitätsbibliothek Dresden (SLUB), `Mscr.Dresd.R.310`. La SLUB indique une [Public Domain Mark 1.0](https://creativecommons.org/publicdomain/mark/1.0/) pour la reproduction.

- [Notice et droits de la SLUB](https://katalog.slub-dresden.de/id/0-1646762169)
- [Description matérielle et provenance](https://www.slub-dresden.de/en/explore/manuscripts/the-maya-codex)
- [Fichier PDF institutionnel](https://digital.slub-dresden.de/data/kitodo/codedrm_280742827/codedrm_280742827_tif/jpegs/codedrm_280742827.pdf)
- [Historique des fac-similés de 1880 et 1892](https://www.slub-dresden.de/besuchen/ausstellungen-corty-galerie/archiv-der-ausstellungen/ausstellungen-2012/weltuntergang-2012-ausstellungskatalog/der-codex-dresdensis-in-faksimile-ausgaben)


## P20 · Deux pages des tables d’éclipses

**Témoins localisés.** La SLUB identifie les pages 51 à 58 comme les tables d’éclipses. La cote interne **F03** sur `main` conserve le PDF intégral et deux images provenant du groupe **ORIGINAL** de la notice METS de **Mscr.Dresd.R.310**. Les pages **53 et 54** correspondent aux vues **56 et 57** du PDF. [Description de la SLUB](https://www.slub-dresden.de/en/explore/manuscripts/the-dresden-maya-codex/content) · [Présentation des deux pages, University of Kentucky](https://uknowledge.uky.edu/world_mexico_codices/2/).

**Ce qui a été examiné.** Les deux pages ont été ouvertes et leurs deux registres examinés. La page 53 montre des figures au milieu de séries de signes et de nombres écrits en points et barres. En bas de la page 54 (D54b), un disque est encadré par deux formes contrastées, dont l’une sombre est traversée par deux éléments en diagonale. Le détail a été comparé au motif d’éclipse solaire étudié par Péter Bíró, Barbara MacLeod et Michael Grofe. Leur identification du signe central comme signe du Soleil est une lecture publiée. Les glyphes qui l’entourent n’ont pas été transcrits lors de cette lecture. [Étude épigraphique, section Dresden 54b](https://revistas-filologicas.unam.mx/estudios-cultura-maya/index.php/ecm/article/download/1017/1502?inline=1).

**Copies.** Deux JPEG institutionnels entiers, chacun **3 874 × 7 649 px**, copiés octet pour octet. Crédit · **SLUB Dresden, Mscr.Dresd.R.310**. [Marque du domaine public 1.0](https://creativecommons.org/publicdomain/mark/1.0/).

| Page SLUB | Vue PDF et identifiant IIIF | Fichier de conservation | Octets | SHA-256 |
| --- | --- | --- | ---: | --- |
| 53 | 56 · [PHYS_0056](https://iiif.slub-dresden.de/iiif/2/280742827/canvas/PHYS_0056) | [page-53-hd.jpg](page-53-hd.jpg) · [SLUB](https://digital.slub-dresden.de/data/kitodo/codedrm_280742827/codedrm_280742827_tif/jpegs/00000056.tif.original.jpg) | 5 096 180 | `cce9dee5f54e1b0b4e8fb1191f2daaab760b079c4c9d6957f79c6ccced4291e2` |
| 54 | 57 · [PHYS_0057](https://iiif.slub-dresden.de/iiif/2/280742827/canvas/PHYS_0057) | [page-54-hd.jpg](page-54-hd.jpg) · [SLUB](https://digital.slub-dresden.de/data/kitodo/codedrm_280742827/codedrm_280742827_tif/jpegs/00000057.tif.original.jpg) | 5 133 883 | `a8d7b07d32695225f0f347bab5a16f20f14a5de2a6f35bbb44adbfedd7a87b67` |

**Recherche ouverte.** Les six autres pages ont depuis été versées à la même définition dans le dossier F03. L’[index des JPEG](../F04-dresde-tables-de-venus/index-des-vues-HD.csv) réunit les références des huit pages. L’édition d’origine du PDF Förstemann de 74 vues reste à identifier. [Fac-similé diffusé sur Wikimedia Commons](https://commons.wikimedia.org/wiki/File:F%C3%B6rstemann_Dresden_Codex.pdf) · [P20, OBS-0188](../../catalogue/observations.csv).

## P20 · Série des huit pages complète en haute définition

Les six JPEG du groupe ORIGINAL manquants (pages 51, 52 et 55–58) ont été examinés et copiés intégralement. Ils complètent les pages 53 et 54. On voit la séparation rouge des registres, les nombres en points et barres et des motifs figurés. Crédit · **SLUB Dresden, Mscr.Dresd.R.310, PPN 280742827**. Les pages 51 à 58 sont les vues 54 à 61 du PDF et les canevas IIIF PHYS_0054 à PHYS_0061. [Description de la SLUB](https://www.slub-dresden.de/en/explore/manuscripts/the-dresden-maya-codex/content) · [Marque du domaine public 1.0](https://creativecommons.org/publicdomain/mark/1.0/).

Les images ont été examinées sur l’ensemble de la page. Les pages 51 et 52 montrent des séries de points et de barres rouges et noirs, réparties de part et d’autre d’une séparation rouge. À la page 57, des figures contrastées apparaissent dans les deux registres. La page 58 porte une bande verticale de signes dans sa partie droite. Les formes sont visibles en haute définition. Les glyphes et les intervalles n’ont pas été transcrits lors de cet examen.

| Page SLUB | Vue PDF et identifiant IIIF | Fichier de conservation | Octets | SHA-256 |
| --- | --- | --- | ---: | --- |
| 51 | 54 · [PHYS_0054](https://iiif.slub-dresden.de/iiif/2/280742827/canvas/PHYS_0054) | [page-51-hd.jpg](page-51-hd.jpg) · [SLUB](https://digital.slub-dresden.de/data/kitodo/codedrm_280742827/codedrm_280742827_tif/jpegs/00000054.tif.original.jpg) | 5 167 806 | `c2b3289a940308e4d6be54c76956993a61636cd1908ed09c86e5ab37e6fac958` |
| 52 | 55 · [PHYS_0055](https://iiif.slub-dresden.de/iiif/2/280742827/canvas/PHYS_0055) | [page-52-hd.jpg](page-52-hd.jpg) · [SLUB](https://digital.slub-dresden.de/data/kitodo/codedrm_280742827/codedrm_280742827_tif/jpegs/00000055.tif.original.jpg) | 5 076 340 | `50b586b6111a3233bae8b5ff333b80bc89ec385d64bd486a373a77cfa7a2ae01` |
| 55 | 58 · [PHYS_0058](https://iiif.slub-dresden.de/iiif/2/280742827/canvas/PHYS_0058) | [page-55-hd.jpg](page-55-hd.jpg) · [SLUB](https://digital.slub-dresden.de/data/kitodo/codedrm_280742827/codedrm_280742827_tif/jpegs/00000058.tif.original.jpg) | 5 097 195 | `2a2a2fa252acaacb6fac4d64668eb71f5648a5bb0c164f03840ee3ee046c551d` |
| 56 | 59 · [PHYS_0059](https://iiif.slub-dresden.de/iiif/2/280742827/canvas/PHYS_0059) | [page-56-hd.jpg](page-56-hd.jpg) · [SLUB](https://digital.slub-dresden.de/data/kitodo/codedrm_280742827/codedrm_280742827_tif/jpegs/00000059.tif.original.jpg) | 5 141 852 | `3f08bc9f01dbe00baecaaf222544f125c0fd507ed6719f4d53ac36ec1a249d6c` |
| 57 | 60 · [PHYS_0060](https://iiif.slub-dresden.de/iiif/2/280742827/canvas/PHYS_0060) | [page-57-hd.jpg](page-57-hd.jpg) · [SLUB](https://digital.slub-dresden.de/data/kitodo/codedrm_280742827/codedrm_280742827_tif/jpegs/00000060.tif.original.jpg) | 5 131 140 | `7861d08ef78b1c12514a60f7eedc9af221de0658bf6d2c9873c5358e47dbcb53` |
| 58 | 61 · [PHYS_0061](https://iiif.slub-dresden.de/iiif/2/280742827/canvas/PHYS_0061) | [page-58-hd.jpg](page-58-hd.jpg) · [SLUB](https://digital.slub-dresden.de/data/kitodo/codedrm_280742827/codedrm_280742827_tif/jpegs/00000061.tif.original.jpg) | 5 300 429 | `6e856a26b85f610e9d38aa113fbc62742911cdbd5ac9ff72eb39d7787dadc49e` |

**Suite de la recherche.** La comparaison du fichier de 74 vues figure ci-dessous. [P20, OBS-0192](../../catalogue/observations.csv).

## P20 · Fac-similé Förstemann, filiation des 74 vues

**Témoin numérique localisé.** Les PDF de FAMSI et de Wikimedia sont identiques octet pour octet. La notice FAMSI attribue la copie à Linda Schele, qui l’avait reçue de Floyd Lounsbury. Les 74 vues sont des images des feuillets, sans couverture ni page de titre. Les vues PDF 30–37 correspondent visuellement aux pages 51–58 de la numérisation SLUB de l’original. Une image JPEG est intégrée à chacune des 74 vues. L’examen a porté sur toute la pagination en planche-contact, sur les huit vues des éclipses et sur les trois points de comparaison ci-dessous. Les glyphes n’ont pas été transcrits. [PDF FAMSI](https://www.famsi.org/mayawriting/codices/pdf/dresden_fors_schele_all.pdf) · [Fichier miroir sur Wikimedia Commons](https://commons.wikimedia.org/wiki/File:F%C3%B6rstemann_Dresden_Codex.pdf).

| Source de comparaison | Vue du PDF de 74 pages | Indice observé |
| --- | ---: | --- |
| Leipzig, 1880, détail de la planche L [SLUB](https://www.slub-dresden.de/en/explore/manuscripts/the-dresden-maya-codex/repoduction) | 29 | Les deux figures sur fond bleu-vert du détail se retrouvent dans le registre supérieur. La vue PDF est recadrée sur le feuillet. |
| Dresde, R. Bertling, deuxième édition, 1892, planche XXI, **Lit.var.7.i** [SLUB](https://www.slub-dresden.de/besuchen/ausstellungen-corty-galerie/archiv-der-ausstellungen/ausstellungen-2012/weltuntergang-2012-ausstellungskatalog/der-codex-dresdensis-in-faksimile-ausgaben) | 21 | Concordance des figures et des lignes de signes. La planche institutionnelle montre le numéro romain, le cadre et une marque d’exemplaire, hors du cadrage du PDF. |
| Dresde, R. Bertling, deuxième édition, 1892, planche XXXVI, **Lit.var.7.i** [SLUB](https://www.slub-dresden.de/besuchen/ausstellungen-corty-galerie/archiv-der-ausstellungen/ausstellungen-2012/weltuntergang-2012-ausstellungskatalog/der-codex-dresdensis-in-faksimile-ausgaben) | 65 | Même disposition des figurations vertes et des trois registres. La vue 36 du PDF représente un autre feuillet, qui correspond à la page 57 des tables d’éclipses. |

**Édition et dépositaire de l’exemplaire imprimé à établir.** La couverture de **Lit.var.7.i** porte la mention de deuxième édition. La SLUB indique que l’ordre des planches a changé entre 1880 et 1892 et signale un retirage photographique de 1962 avec une autre modification de l’ordre. Le contenu commun et l’ordre du PDF recadré ne suffisent donc pas à attribuer un tirage ou une cote à l’exemplaire Schele–Lounsbury. Retrouver la couverture, la page de titre ou le dossier de numérisation de l’exemplaire Schele–Lounsbury. Faire préciser sa cote et les conditions propres à la conservation et à la rediffusion du PDF.

**Vérification et droits.** Les deux PDF complets ont été téléchargés pour comparaison. Taille commune **100 427 072 octets**, SHA-256 `1a79186d6f462589e9bcde761bb93b4ee7453b18d26b4c0c8c9b44cc8aa7c5c4`. La mention de domaine public sur Wikimedia et les conditions de publication des images de FAMSI sont relevées séparément. FAMSI autorise l’accès pour l’étude et demande une autorisation de publication pour les images de ses collections. Le régime précis de cette numérisation recadrée reste à confirmer. Les PDF consultés n’ont pas été versés au fonds. Crédit de la source numérique · FAMSI, provenance Schele–Lounsbury indiquée par FAMSI. [Conditions de publication FAMSI](https://www.famsi.org/research/copyright.htm) · [P20, OBS-0193](../../catalogue/observations.csv).
