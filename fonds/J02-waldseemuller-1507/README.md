# J02 · Mappemonde de Waldseemüller, 1507

Martin Waldseemüller, *Universalis cosmographia*, 1507. Library of Congress, Geography and Map Division. Cote `G3200 1507 .W3`, identifiant `2003626426`. Le projet cartographique prend forme à Saint-Dié, dans la Lorraine actuelle. La Library of Congress identifie cette carte comme le premier document connu qui porte le nom *America* et décrit son exemplaire comme le seul survivant connu du premier tirage.

Le fac-similé numérique assemble les douze feuilles de l’objet. Le JPEG 2000 de diffusion, de 29 700 × 16 500 px, a été récupéré directement auprès de la Library of Congress. L’[aperçu](apercu-2400.jpg) donne une vue lisible de l’assemblage. Le [fichier IIIF](info-iiif.json) conserve les dimensions et les paramètres du service.

## Reconstituer et vérifier

Les 18 fragments suivent l’ordre numérique du fichier source. Depuis ce dossier  après vérification des fragments avec `sha256sum -c SHA256SUMS` :

```sh
cat waldseemuller-1507.jp2.part-* > waldseemuller-1507.jp2
printf '%s  %s\n' '42d31a4188e6b9d9339ff5b832955529d7f3955fbd60dd69583b8998e106be52' 'waldseemuller-1507.jp2' | sha256sum -c -
```

Le fichier reconstitué contient 73 835 602 octets.

## Provenance et droits

Crédit : Library of Congress, Geography and Map Division. La carte figure dans la sélection [Free to Use and Reuse](https://www.loc.gov/free-to-use/discovery-and-exploration/).

- [Notice et description des douze feuilles](https://www.loc.gov/item/2003626426/)
- [Fichier JPEG 2000 source](https://tile.loc.gov/storage-services/service/gmd/gmd3/g3200/g3200/ct000725.jp2)


## P19 · Les douze vues numérotées et le verso recherché

**Témoins localisés.** La cote **J02** sur `main` conserve désormais le PDF institutionnel [*Analyzing Maps*](analyzing-maps-loc.pdf) de la Library of Congress. Les vues **8 à 19** de ce document présentent les douze secteurs numérotés d’après le recto de la carte. Chaque vue porte une référence à [ct000725C](https://hdl.loc.gov/loc.gmd/g3200.ct000725C). Les deux PDF de plus grande définition du dossier pédagogique ont aussi été ouverts. Leurs douze bas de page donnent les mêmes numéros, dans l’ordre 1–12. La grille ci-dessous place les vues comme sur l’assemblage **ct000725**. La numérotation descend chaque colonne. Dans *Analyzing Maps*, les vues des feuilles 7 à 12 sont présentées dans l’ordre inverse, à partir de la page PDF 14.

| Feuille LOC | Ligne | Colonne | PDF conservé | PDF de plus grande définition |
| --- | ---: | ---: | --- | --- |
| 1 | 1 | 1 | [Vue 8](analyzing-maps-loc.pdf#page=8) | [Partie 1, vue 1](https://www.loc.gov/static/classroom-materials/waldseemullers-map-world-1507/documents/part1.pdf#page=1) |
| 2 | 2 | 1 | [Vue 9](analyzing-maps-loc.pdf#page=9) | [Partie 1, vue 2](https://www.loc.gov/static/classroom-materials/waldseemullers-map-world-1507/documents/part1.pdf#page=2) |
| 3 | 3 | 1 | [Vue 10](analyzing-maps-loc.pdf#page=10) | [Partie 1, vue 3](https://www.loc.gov/static/classroom-materials/waldseemullers-map-world-1507/documents/part1.pdf#page=3) |
| 4 | 1 | 2 | [Vue 11](analyzing-maps-loc.pdf#page=11) | [Partie 1, vue 4](https://www.loc.gov/static/classroom-materials/waldseemullers-map-world-1507/documents/part1.pdf#page=4) |
| 5 | 2 | 2 | [Vue 12](analyzing-maps-loc.pdf#page=12) | [Partie 1, vue 5](https://www.loc.gov/static/classroom-materials/waldseemullers-map-world-1507/documents/part1.pdf#page=5) |
| 6 | 3 | 2 | [Vue 13](analyzing-maps-loc.pdf#page=13) | [Partie 1, vue 6](https://www.loc.gov/static/classroom-materials/waldseemullers-map-world-1507/documents/part1.pdf#page=6) |
| 7 | 1 | 3 | [Vue 19](analyzing-maps-loc.pdf#page=19) | [Partie 2, vue 1](https://www.loc.gov/static/classroom-materials/waldseemullers-map-world-1507/documents/part2.pdf#page=1) |
| 8 | 2 | 3 | [Vue 18](analyzing-maps-loc.pdf#page=18) | [Partie 2, vue 2](https://www.loc.gov/static/classroom-materials/waldseemullers-map-world-1507/documents/part2.pdf#page=2) |
| 9 | 3 | 3 | [Vue 17](analyzing-maps-loc.pdf#page=17) | [Partie 2, vue 3](https://www.loc.gov/static/classroom-materials/waldseemullers-map-world-1507/documents/part2.pdf#page=3) |
| 10 | 1 | 4 | [Vue 16](analyzing-maps-loc.pdf#page=16) | [Partie 2, vue 4](https://www.loc.gov/static/classroom-materials/waldseemullers-map-world-1507/documents/part2.pdf#page=4) |
| 11 | 2 | 4 | [Vue 15](analyzing-maps-loc.pdf#page=15) | [Partie 2, vue 5](https://www.loc.gov/static/classroom-materials/waldseemullers-map-world-1507/documents/part2.pdf#page=5) |
| 12 | 3 | 4 | [Vue 14](analyzing-maps-loc.pdf#page=14) | [Partie 2, vue 6](https://www.loc.gov/static/classroom-materials/waldseemullers-map-world-1507/documents/part2.pdf#page=6) |

**Ce qui a été lu.** Les douze bas de page et la position des secteurs ont été comparés sur les images et à l’assemblage. Sur la vue de la feuille **3** (en bas à gauche), on lit **AMERICA** dans la partie méridionale du continent figuré et **VNIVERSALIS COSMOGRAPHIA** dans la bordure inférieure. Le nom est aussi visible près du bas de la vue de la feuille 2. Le cadrage pédagogique se recouvre localement. Les numéros de ces images indiquent leur position et ne suffisent pas à déterminer les limites exactes des supports physiques.

**Document recherché.** La [notice originale](https://www.loc.gov/item/2003626426/) atteste deux cachets de Waldburg-Wolfegg au verso de la feuille supérieure gauche. Elle signale également des filigranes en forme de couronne et des annotations dans une marge. Les cachets ont été repérés sur notice. L’existence d’une photographie consultable de ce verso reste à confirmer. Le [compte rendu de conservation](https://www.loc.gov/loc/lcib/0309/conserve.html) mentionne un relevé photographique avant traitement. Il situe l’ex-libris de Johann Schöner sur le plat intérieur du portefeuille, un emplacement distinct des cachets du verso de la carte. Les pages cartographiques du PDF conservé présentent le recto.

**Copie et droits.** Le PDF de 20 pages a été copié intégralement, octet pour octet. Crédit · Library of Congress, programme Teaching with Primary Sources et Geography and Map Division, **G3200 1507 .W3**, **LCCN 2003626426**. [Fichier PDF institutionnel](https://www.loc.gov/static/programs/teachers/professional-development/documents/Analyzing-Maps-Activity.pdf) · [Conditions de réutilisation des ressources pédagogiques](https://ask.loc.gov/teacher-resources/faq/372120) · [Carte et droit de réutilisation](https://www.loc.gov/free-to-use/discovery-and-exploration/).

| Fichier conservé | Octets | SHA-256 |
| --- | ---: | --- |
| [analyzing-maps-loc.pdf](analyzing-maps-loc.pdf) | 5 820 967 | `99f7c8bf03f312985534da72190d8e78d6423bcc0d8e4ebd7dd33963ea239082` |
| [index-des-douze-feuilles.csv](index-des-douze-feuilles.csv) | 2895 | `3b23779b135e1d751c40801a5f6886df4d56a4ca90dcb0b2f291951bc05ee7f7` |

Empreintes des deux PDF de plus grande définition consultés · partie 1 `415f92a88de493ae21306fbc355ac98ef7d0998cb3f5a6ea300cb5eced9cf884` · partie 2 `14572181e0d6f0beab3558882307a547be5f03ef9da144158b614d230fea03f3`. [P19, OBS-0190](../../catalogue/observations.csv).
