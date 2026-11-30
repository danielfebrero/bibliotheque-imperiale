# D07 · Jacques Sennacques à Pierre Le Pers · la lettre restée fermée

Le 31 juillet 1697, Jacques Sennacques écrit de Lille à son cousin Pierre Le Pers, marchand à La Haye. C’est sa seconde demande. Il souhaite recevoir un extrait légalisé du décès de Daniel Le Pers, survenu selon sa lettre en décembre 1695 à La Haye. Le « 10 » au crayon rouge sur le pli indique le port à percevoir, dix stuivers. La demande a traversé trois siècles dans le coffre postal de la collection Brienne. Le projet identifie la pièce par les cotes DB-1627 et UH0217. [Notice de l’objet et de sa pliure](https://letterlocking.org/uh0217) · [Édition scientifique](https://doi.org/10.1038/s41467-021-21326-w)

En 2021, l’équipe de Jana Dambrogio, Amanda Ghassaei, Daniel Starza Smith, Holly Jackson et leurs collègues a publié la première lecture de l’intérieur de ce pli. La microtomographie aux rayons X a permis de reconstruire la surface écrite en gardant le pli fermé. Rebekah Ahrendt, Nadine Akkerman et David van der Linden ont établi la transcription et la traduction. Le texte comporte deux lacunes signalées dans la première partie. [Présentation du MIT](https://news.mit.edu/2021/researchers-virtually-open-sealed-historic-letters-0302) · [Article et attribution des travaux](https://pmc.ncbi.nlm.nih.gov/articles/PMC7925573/)

## Lire la lettre

| Document | Usage |
|---|---|
| [Note scientifique avec images, transcription et traduction](DB-1627-note-1.pdf) | Extrait des pages 1–5 du supplément publié. Page 3, le pli et l’image numérique de l’intérieur. Page 4, la transcription française. Page 5, la traduction anglaise. Les deux lacunes sont signalées dans l’édition. |
| [Face portant l’adresse](NL-HaMuscom_00046_DB-1627_01.tif) | TIFF d’origine, 1 244 × 707 pixels. L’adresse et le tarif rouge s’y lisent directement. |
| [Revers du pli fermé](NL-HaMuscom_00046_DB-1627_02.tif) | TIFF d’origine, 1 247 × 701 pixels. |
| [Images issues de la tomographie](https://dataverse.harvard.edu/api/access/datafile/4180426) | ZIP original du dépôt de recherche, également conservé ici en six fragments sans réencodage. Il contient 178 images BMP correspondant aux surfaces calculées. |

Le PDF reprend la page de titre et la note 1 complète du supplément. Les cinq pages ont été extraites sans recadrage et leur rendu a été comparé à celui des cinq pages sources. Le ZIP contient les textures de surface nécessaires pour examiner l’écriture. Les projections et volumes de travail constituent des dépôts de recherche distincts. [Supplément intégral, 23 pages](https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41467-021-21326-w/MediaObjects/41467_2021_21326_MOESM1_ESM.pdf) · [Résultats et métadonnées Dataverse](https://doi.org/10.7910/DVN/QXQ39L)

## Reconstituer le ZIP des 178 textures

[Fragment 1](DB-1627_texturing_results.zip.part01) · [Fragment 2](DB-1627_texturing_results.zip.part02) · [Fragment 3](DB-1627_texturing_results.zip.part03) · [Fragment 4](DB-1627_texturing_results.zip.part04) · [Fragment 5](DB-1627_texturing_results.zip.part05) · [Fragment 6](DB-1627_texturing_results.zip.part06)

Depuis ce dossier, assembler les six fragments dans l’ordre numérique.

```sh
cat DB-1627_texturing_results.zip.part0[1-6] > DB-1627_texturing_results.zip
sha256sum DB-1627_texturing_results.zip
unzip -t DB-1627_texturing_results.zip
```

Le fichier reconstitué fait 35 613 335 octets. SHA-256 `a3e8dbbf7cc58bde1c8a7d7a026b3dad2acabc22c0d11f887e054133ebb9dcf9`. MD5 publié par Harvard Dataverse `774de4db1d07cf6f2b5719b555dba3aa`. Les deux TIFF ont également été vérifiés contre les MD5 du dépositaire. Les SHA-256 de chaque fichier et fragment figurent dans le [manifeste](../../manifest-fichiers.csv).

## Attribution et réutilisation

Original conservé à Sound & Vision, La Haye, collection Brienne. Les notices Harvard Dataverse version 2.0 des photographies et des résultats informatiques portent la mention CC0 1.0. L’article et son supplément paraissent dans *Nature Communications*, 12, 1184 (2021), sous CC BY 4.0, sous réserve des crédits spécifiques indiqués dans la publication. Le fichier de lecture est un extrait paginé du supplément de Dambrogio et al. [Photographies de la collection](https://doi.org/10.7910/DVN/2CPWNS) · [Résultats numériques](https://doi.org/10.7910/DVN/QXQ39L) · [Licence de la publication](https://creativecommons.org/licenses/by/4.0/)

[Registre des recherches du Tour 07](../../registre-tour-07.csv)
