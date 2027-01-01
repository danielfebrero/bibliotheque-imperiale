# F03 · Codex maya de Dresde

Manuscrit maya yucatèque du postclassique tardif, daté vers 1300–1521 par la SLUB. Cote `Mscr.Dresd.R.310`. Les 39 feuillets d’écorce pliés en accordéon portent des calendriers rituels et des tables astronomiques. La SLUB documente une provenance en contexte colonial et un achat à Vienne en 1739.

Le PDF est celui que la SLUB diffuse pour l’ensemble du manuscrit. Ses 78 images font chacune 1 000 × 2 024 px. Le [tableau des vues](ordre-des-vues.csv) garde l’ordre fourni par la bibliothèque, les libellés de pagination et les quatre vues repérées `[0]`. Le [manifeste IIIF](manifest-iiif.json) et la [notice METS](notice-mets.xml) sont conservés tels que diffusés. La notice METS répertorie aussi les JPEG de définition supérieure. Les pages 53 et 54 sont conservées ci-dessous. Les six pages de Vénus sont sous [F04](../F04-dresde-tables-de-venus/README.md).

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

**Recherche ouverte.** Les pages 51, 52 et 55–58 sont identifiées dans le PDF et l’[index des JPEG](../F04-dresde-tables-de-venus/index-des-vues-HD.csv). Elles restent à verser à cette définition. L’édition d’origine du PDF Förstemann de 74 vues reste à identifier. [Fac-similé diffusé sur Wikimedia Commons](https://commons.wikimedia.org/wiki/File:F%C3%B6rstemann_Dresden_Codex.pdf) · [P20, OBS-0188](../../catalogue/observations.csv).
