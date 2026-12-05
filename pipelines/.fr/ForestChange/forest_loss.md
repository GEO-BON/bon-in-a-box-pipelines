_Auteur(s): Maria Isabel Arce-Plata, Guillaume Larocque, Jurie Theron, and Samara Manzin_

## Présentation

Le pipeline Mesurer le changement forestier utilise les données Global Forest Watch (GFW) pour cartographier les pertes forestières, les gains forestiers et les forêts de référence sans changement détecté. Exécutez-le pour l’ensemble de la zone sélectionnée avec un seuil minimum de couvert forestier, ou les limites de la sous-région d’approvisionnement et fixez un seuil distinct pour chaque sous-région.

## Utilisations

Utiliser le pipeline pour localiser les pertes forestières, comparer la part des forêts de référence perdues entre les sous-régions et résumer les changements forestiers dans les hectares aux fins de la surveillance, de la planification de la conservation ou de l’établissement de rapports.

## Limites du pipeline

- GFW perte de couverture arborescente enregistre l’enlèvement du couvert. Il peut refléter la déforestation permanente, la récolte, le feu ou d’autres perturbations.
- Les années choisies déterminent l’analyse des pertes. La couche de gain forestier couvre la période de source fixe 2000-2012.
- La résolution des données sources et l’exactitude de la classification limitent la fiabilité de la détection des changements petits ou fragmentés. Le choix d’une cellule de sortie plus petite n’améliore pas le détail de la source.
- Les résultats couvrent la zone sélectionnée dans la couverture GFW disponible. Lorsque vous fournissez des sous-régions, les résultats couvrent leur chevauchement avec cette zone.

## Avant de commencer

Choisissez un système de coordonnées de référence (SCR) projeté qui utilise des mètres. Préparez un fichier géoréférencé si vous prévoyez d’utiliser un polygone ou raster. Pour l’établissement des rapports sous-régionaux, préparer un GeoPackage avec une couche de polygone et un champ d’attribut contenant les noms. Utiliser des sous-régions non chevauchantes. Le pipeline combine des caractéristiques avec le même nom.

## Exécution du pipeline

### Entrées du pipeline

| Entrée | Quoi entrer |
| --- | --- |
| Type de zone | Choisissez **Pays ou région** pour utiliser le emprise sélectionné, **Polygon** pour clipser à une limite téléchargée, ou **raster** pour utiliser l’étendue rectangulaire du raster téléchargé. |
| Pays, région, emprise et sortie SCR | Sélectionnez un SCR projeté qui utilise des mètres. En mode **Pays ou région**, sélectionnez un pays ou une région ou dessinez un emprise. |
| Dossier régional | Fournir un polygone ou un raster géoréférencé pour le type de zone correspondant. Laissez ce blanc pour **Pays ou région**. |
| Taille des cellules de sortie (mètres) | Réglez la longueur latérale de chaque cellule de sortie carrée, par exemple 50 mètres. |
| Année initiale et année finale | Choisissez un année initiale de 2000 ou plus tard et un année finale après le année initiale, jusqu’en 2020. La perte de forêt est mesurée après le année initiale par le année finale. |
| Limites de la sous-région (facultatif) | Choisissez la sous-région GeoPackage ou laissez-la vide pour analyser la zone sélectionnée dans son ensemble. |
| Champ de nom de sous-région | Lorsque vous utilisez des sous-régions, entrez le nom exact du champ d’attribut du GeoPackage, tel que `group`. |
| Seuils minimaux de couverture des arbres | Lorsque vous utilisez des sous-régions, collez l’en-tête `region, threshold` suivi d’une ligne par sous-région. Faites correspondre les noms des polygones et la capitalisation, et entrez un pourcentage de 0 à 100. Si le champ n’accepte qu’une seule ligne, séparer les lignes avec un backslash (`\`). |
| Superficie totale minimum couvert arboré (%) (facultatif) | Lorsque les limites de la sous-région sont vides, inscrivez un pourcentage de 0 à 100 pour toute la zone. La valeur par défaut est de 15 %. |

Pour la configuration Guinée, choisissez **Pays ou région**, sélectionnez Guinée, et sélectionnez le groupe `gin_admbnda_adm1_ocha.gpkg` en tant que **Limites de sous-région**. Entrez `group` en tant que champ **Nom de sous-région** et collez ce qui suit dans **Seuils minimums de couverture des arbres**. [Voir à quoi ressemblent les sous-régions dans l’exemple de la Guinée](https://github.com/user-attachments/assets/e6ccac41-c645-4de0-88a1-ef24a94a6c8a).

```text
region, threshold
Forest Guinea, 25
Maritime Guinea, 15
Middle Guinea, 15
Upper Guinea, 15
```

### Étapes du pipeline

#### 1. Télécharger les données Global Forest Watch

Le pipeline récupère 2000 pourcentages de couvert forestier, la perte de forêt annuelle et la couche de gain forestier pour la zone sélectionnée. Il prépare séparément la perte rasters pour la perte à travers la année initiale et la perte après la année initiale à travers la année finale. [Catalogue GEO BON STAC](https://stac.geobon.org/).

#### 2. Mesurer l’évolution des forêts

Le pipeline applique le seuil minimum de couverture d’arbres à la couverture d’arbres raster de 2000. Pour un année initiale après 2000, il élimine la forêt perdue au cours de cette année pour établir la forêt de référence. Il combine la valeur de référence avec la perte et le gain de rasters, clarifie les résultats à la limite d’analyse, et les résume dans toute la zone et par sous-région lorsqu’ils sont fournis.

### Sorties du pipeline

| Produit | Comment le lire |
| --- | --- |
| Carte des changements forestiers (raster) | GeoTIFF avec des valeurs `1` pour aucun changement détecté dans la forêt de référence, `2` pour la perte forestière et `3` pour le gain forestier. |
| Zone de changement forestier (ha) | Tableau à barres montrant les hectares dans chaque catégorie de changement. |
| Pertes forestières (% de la forêt de référence) | Graphique à barres montrant la superficie de perte divisée par la somme de la superficie de perte et de la superficie forestière de référence inchangée. Le gain est exclu du dénominateur. Une barre manquante peut indiquer que la zone n’avait pas de forêt de référence. |
| GFW couvert arboré en 2000 | Source raster avec pourcentages de couvert arboricole pour 2000. |
| GFW gain forestier | Source raster montrant le gain détecté au cours de la période 2000-2012. |
| GFW perte pendant la période d’analyse | Source raster montrant la perte de couvert détectée après le année initiale par le année finale. |

La zone **Analyse totale** dans les graphiques résume la carte fusionnée. En ce qui concerne les sous-régions, les graphiques montrent également les résultats pour chaque sous-région analysée.

## Exemple

## Dépannage

- **La couche limite sélectionnée ne contient pas le champ de noms de sous-région demandé. ** Vérifiez les champs disponibles dans le message d’erreur. Pour l’exemple Guinée, sélectionnez `gin_admbnda_adm1_ocha.gpkg` et entrez `group`.
- **Déplacement de seuils de couvert forestier pour une sous-région**. Vérifier les noms et la capitalisation par rapport au GeoPackage et fournir exactement une ligne par sous-région analysée.
- **Le tableau des seuils est rejeté. ** Coller la table directement dans le champ texte. Utilisez l’en-tête `region, threshold` et entrez les numéros de 0 à 100 sans signe pour cent.
- **Le SCR est en latitude et longitude ou n’utilise pas de mètres. ** Sélectionnez un SCR projeté avec des unités de mètres.
- **La zone d’analyse ne chevauche aucune sous-région fournie**. Vérifier que le pays sélectionné, emprise, polygone ou l’étendue raster chevauche les polygones sous-régionaux fournis.

## Références

- Hansen, M. C., et al. (2013). High-Resolution Global Maps of 21st-Century Forest Cover Change. _Science, 342_(6160), 850–853. [DOI](https://doi.org/10.1126/science.1244693).
- Hansen/UMD/Google/USGS/NASA. Global Forest Change data. [Global Forest Watch](https://www.globalforestwatch.org/map/).
