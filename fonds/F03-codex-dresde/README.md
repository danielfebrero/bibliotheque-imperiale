# F03 · Codex maya de Dresde

Manuscrit maya yucatèque du postclassique tardif, daté vers 1300–1521 par la SLUB. Cote `Mscr.Dresd.R.310`. Les 39 feuillets d’écorce pliés en accordéon portent des calendriers rituels et des tables astronomiques. La SLUB documente une provenance en contexte colonial et un achat à Vienne en 1739.

Le PDF est celui que la SLUB diffuse pour l’ensemble du manuscrit. Ses 78 images font chacune 1 000 × 2 024 px. Le [tableau des vues](ordre-des-vues.csv) garde l’ordre fourni par la bibliothèque, les libellés de pagination et les quatre vues repérées `[0]`. Le [manifeste IIIF](manifest-iiif.json) et la [notice METS](notice-mets.xml) sont conservés tels que diffusés. La notice METS répertorie aussi les JPEG de définition supérieure, à relever lors du prochain versement.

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
