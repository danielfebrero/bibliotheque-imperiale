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
