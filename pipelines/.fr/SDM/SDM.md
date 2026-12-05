# Modèles de répartition des espèces (SDM)

## Présentation

La répartition des espèces est un EBV important dans la classe des espèces. Il est essentiel de savoir où sont les espèces pour comprendre les modèles de biodiversité et orienter les efforts de conservation. Toutefois, moins de 10 % du monde est bien échantillonné, et même les réseaux d’observation de la biodiversité les plus anciens et bien échantillonnés présentent des lacunes importantes. L’information sur les espèces occurrences est souvent clairsemée et fortement biaisée spatialement et taxonomiquement, ce qui nécessite des modèles de répartition des espèces (SDM) pour combler ces lacunes et fournir une meilleure idée, moins biaisée, de l’endroit où se trouvent les espèces. SDM sorties être utilisé comme base clé couches pour une grande variété d’objectifs, y compris : créer des cartes pour l’établissement des priorités d’échantillonnage, quantifier l’impact des facteurs de stress environnementaux sur les espèces, cartographier l’aptitude de l’habitat pour les espèces en péril, cartographier les points chauds de la biodiversité à travers le paysage, identifier l’emplacement des priorités de conservation et l’expansion de aire protégée, identifier les lacunes d’échantillonnage et les emplacements nécessaires pour l’échantillonnage futur, et calculer une gamme d’indicateurs de biodiversité, y compris l’Indice d’habitat des espèces (SHI), l’indice de protection des espèces (IPS)

## Choisir une approche SDM

Le dépôt comprend trois pipelines SDM. Leurs données d’entrée et leurs approches de modélisation diffèrent, et choisissez la méthode qui correspond aux données disponibles et à l’objectif d’analyse.

| Méthode | Approche fondée sur les données et la modélisation | Principale distinction |
| --- | --- | --- |
| [MaxEnt](#maxent) | Modélisation de la présence-arrière-plan | Modéliser la pertinence relative de l’habitat à partir des espèces occurrences et des prédicteurs environnementaux. |
| [Arbres de régression boostés (BRT)](#boosted-regression-trees-brt) | Modélisation de l’absence de présence | Nécessite des données d’absence ou des pseudo-absences générées; les résultats peuvent dépendre fortement de la façon dont les pseudo-absences sont générées. |
| [ewlgcpSDM (mapSpecies)](#ewlgcpsdm-mapspecies) | Modélisation ponctuelle pondérée par la présence seulement | Utilise un ajustement pondéré par l’effort; le pipeline actuel n’utilise pas encore la composante spatiale de la méthode. |

## MaxEnt

**Auteur(s):** [Sarah Valentin](https://orcid.org/0000-0002-9028-681X), [Guillaume Larocque](https://orcid.org/0000-0002-5967-9156), [François Rousseu](https://orcid.org/0000-0002-2400-2479)

**Statut de révision:** En développement

### Présentation
  Le pipeline MaxEnt construit un modèle de répartition des espèces à l’aide des enregistrements occurrence du [Système mondial d’information sur la biodiversité (GBIF)](https://www.gbif.org/) et du raster couches environnemental du [Catalogue GEO BON STAC](https://stac.geobon.org/). Le pipeline récupère les observations GBIF pour le taxon sélectionné ou taxons, nettoie les coordonnées occurrence, élimine les prédicteurs environnementaux hautement colinéaires, génère points d’arrière-plan, et s’adapte à un modèle MaxEnt en utilisant l’ENMeval package R (Kass et al. 2021). MaxEnt est une approche de modélisation de la présence-arrière-plan, ce qui signifie qu’elle compare la présence d’espèces connues avec les conditions environnementales de fond dans le zone d’étude. Le MaxEnt SDM est exécuté par 1\) partitionnant occurrence et points d’arrière-plan en sous-ensembles pour la formation et l’évaluation, 2\) construisant le modèle avec différents paramètres algorithmiques (modélisation), et 3\) évaluant leurs performances ([voir la vignette du paquet](https://jamiemkass.github.io/ENMeval/articles/ENMeval-2.0-vignette.html#partition)). Enfin, le pipeline calcule l’intervalle de confiance à 95 % à l’aide de techniques de piégeage et de validation croisée.

  Le pipeline évalue différents paramètres MaxEnt, y compris classes de variables et les multiplicateurs de régularisation, et sélectionne un modèle à l’écoute en fonction des performances du modèle. Il produit une qualité d’habitat prédiction raster, des enregistrements occurrence nettoyés, des prédicteurs environnementaux sélectionnés, une DOI de téléchargement GBIF et une raster résumant la variabilité entre les modèles.

### Utilisations

  Les DSM prédisent où les espèces sont susceptibles de se produire en fonction d’une série de variables environnementales associées au occurrences connu (Peterson, 2001; Elith et Leathwick, 2009). Le pipeline MaxEnt peut être utilisé pour estimer la répartition potentielle ou la pertinence relative de l’habitat d’une ou de plusieurs espèces dans un zone d’étude sélectionné. Sorties peut appuyer la planification de la conservation, l’établissement de priorités en matière d’échantillonnage, l’identification des points chauds de la biodiversité, la planification aire protégée, l’évaluation des risques pour les espèces préoccupantes de conservation et les évaluations de l’impact environnemental.

  Les résultats peuvent également être utilisés comme intrants pour d’autres analyses et indicateurs de la biodiversité, comme l’identification des zones où les espèces sont susceptibles de se produire, la comparaison de la qualité de l’habitat prévue d’une région à l’autre ou la mise en évidence des zones où un échantillonnage occurrence supplémentaire peut être nécessaire. Comme le pipeline récupère à la fois les observations GBIF et le prédicteur environnemental couches, il fournit un flux de travail reproductible pour produire des cartes de distribution des espèces à partir de données publiques sur la biodiversité et l’environnement.

### Limites du pipeline

  * MaxEnt utilise des données de présence-arrière-plan, non confirmées. Prédictions doit être interprété comme une aptitude relative à l’habitat ou un potentiel relatif occurrence, et non comme une présence ou une absence confirmées d’espèces.

  * Les enregistrements GBIF peuvent contenir des biais spatiaux, taxonomiques et temporels. Le pipeline applique des étapes de nettoyage des coordonnées, mais les utilisateurs doivent toujours inspecter les présences nettoyées et interpréter les résultats avec prudence, en particulier pour les régions ou les taxons mal échantillonnés.

  * La qualité du modèle dépend fortement du nombre et de la qualité des enregistrements occurrence. Un très petit nombre de présences nettoyées peut produire prédictions peu fiable.

  * Le choix des prédicteurs environnementaux, la méthode d’échantillonnage de fond, classes de variables, les multiplicateurs de régularisation et la méthode de partitionnement peuvent affecter sorties du modèle. Les utilisateurs doivent considérer le modèle comme sensible à ces paramètres, en particulier pour les analyses finales.

  * Les prédicteurs environnementaux doivent être pertinents sur le plan écologique pour l’espèce à l’étude. L’inclusion de nombreux prédicteurs corrélés ou non pertinents peut réduire la capacité d’interprétation et augmenter le risque de suradaptation.

  * Le pipeline estime la pertinence en fonction du prédicteur couches fourni par l’utilisateur. Il ne tient pas compte directement des limites de dispersion, des interactions biotiques, des obstacles à l’utilisation des terres, de la détectabilité des espèces ou des changements environnementaux futurs, à moins que ces facteurs ne soient représentés dans les données d’entrée.

  * De plus grandes zones d’étude, des résolutions spatiales plus fines, plus de prédicteurs environnementaux et plus de modèles augmentent le temps de calcul et l’utilisation de la mémoire.

### Avant de commencer

  Une clé d’API GBIF est nécessaire pour exécuter ce pipeline et peut être ajoutée dans le fichier runner.env.

  Avant Exécution du pipeline, choisissez le taxon ou taxons que vous souhaitez modéliser et assurez-vous que les noms correspondent à la colonne vertébrale taxonomique GBIF. Les noms d’espèces peuvent être vérifiés sur le [Site web GBIF](https://www.gbif.org/).

  Sélectionnez un zone d’étude en utilisant les entrées emprise et SCR. La résolution SCR et la résolution spatiale déterminent l’échelle de l’analyse, donc choisissez un SCR approprié pour la région et assurez-vous que la résolution spatiale se trouve dans les unités de ce SCR.

  Choisissez le prédicteur environnemental couches du [Catalogue STAC](https://stac.geobon.org/) qui est écologiquement pertinent pour l’espèce à l’étude. Par exemple, le climat, la végétation, altitude, couverture du sol ou les prédicteurs liés à l’habitat peuvent être appropriés selon l’espèce. Évitez d’inclure de nombreux prédicteurs qui représentent le même gradient environnemental sous-jacent.

### Exécution du pipeline
#### Entrées du pipeline
Le pipeline BON in a Box vous permet d’exécuter un SDM pour une région et une espèce spécifiques (ou plusieurs espèces) d’intérêt. Le pipeline possède les intrants suivants :

- **Liste taxons : ** Liste séparée par des virgules de [Taxons](https://en.wikipedia.org/wiki/Taxon). Chaque valeur pourrait être un nom d’espèce, un ordre, une classe, un genre, un royaume ou une famille, tant qu’elle correspond exactement à la colonne vertébrale taxonomique GBIF. Les espèces individuelles peuvent être consultées [sur le site GBIF](https://www.gbif.org/species/).
- **Groupe taxonomique : ** Grand groupe taxonomique utilisé pour récupérer la carte thermique de densité d’observation GBIF pour l’échantillonnage du point de fond. Choisissez le groupe qui correspond le mieux au modèle taxons, ou tous pour toutes les observations GBIF.
- **Emprise et SCR : ** emprise et système de coordonnées de référence définissant l’étendue de l’analyse. Cette étendue est utilisée pour récupérer GBIF occurrences, le prédicteur environnemental rasters, la carte thermique de l’effort d’échantillonnage GBIF et l’étendue de l’étude pour la modélisation.
- **Zone d’étude : ** Polygone du zone d’étude, au format GeoPackage. Pour utiliser un zone d’étude personnalisé, entrez le chemin vers le fichier dans les données utilisateur (par exemple /userdata/study area polygon.gpkg) et il va recouvrir la zone à la forme du polygone. Laisser vide pour utiliser emprise et SCR choisis ci-dessus.
- **Résolution spatiale : ** Résolution spatiale cible pour la carte thermique rasters et GBIF. Les unités doivent correspondre au SCR, par exemple les compteurs pour SCR projeté ou les degrés pour la latitude-longitude SCR.
- **Résolution temporaire : ** Résolution temporelle à utiliser lors de la requête de items STAC par date, dans le format ("P", intervalle de temps et unité de temps, par exemple "P1Y" est annuel, "P1M" est montly et "P1D" est quotidien). Laisser vide si ce n’est pas par date. Si la résolution temporelle est plus grossière que la résolution temporelle des séries chronologiques, le couches sera agrégé avec la méthode d’agrégation choisie ci-dessous.
- **Minimum et année maximale : ** L’utilisateur peut spécifier la plage d’année pour laquelle il souhaite tirer des observations GBIF.
- **STAC URL : ** URL du catalogue STAC utilisé pour récupérer le prédicteur environnemental couches.
- **items de collection STAC : ** Pour tirer items de collection spécifique, entrez le nom de la collection suivi de ’|’ suivi d’un élément id (par exemple "chelsa-clim|bio1"). Pour extraire une collection entière, tapez uniquement le nom de la collection (par exemple "chelsa-clim"). Pour tirer items de collection par date, écrivez le nom de la collection et fournissez une date de début, une date de fin et une résolution temporelle. Si vous tirez un calque carrelé (par exemple https://stac.geobon.org/viewer/gfw-lossyear/_80N_180W), entrez le nom de la collection (par exemple GFW-lossyear), le emprise et la plage de temps si le calque est une série chronologique, et le script assemble automatiquement les carreaux en un calque continu.
- **Nombre de points d’arrière-plan : ** Nombre cible de pseudo-absence/points d’arrière-plan à générer dans l’étendue de l’étude.
- **Méthode : ** Génére points d’arrière-plan en utilisant l’une des six méthodes disponibles. 
  - `random` : points d’arrière-plan sont échantillonnés au hasard dans toute l’étendue de l’étude.
  - `weighted_raster` : points d’arrière-plan sont échantillonnés proportionnellement au nombre d’observations d’un groupe cible dans une densité d’observation raster. 
  - `unweighted_raster` : points d’arrière-plan ne sont échantillonnés que dans des cellules où il y a des observations d’un groupe cible. 
  - `inclusion_buffer` : points d’arrière-plan sont échantillonnés dans un tampon autour des observations. 
  - `thickening` : points d’arrière-plan sont échantillonnés en proportion de la densité locale des observations par échantillonnage dans un tampon autour de chaque observation. 
- **Classes de variables : ** MaxEnt classes de variables contrôle les formes des relations que le modèle peut apprendre entre les espèces occurrence et les prédicteurs environnementaux. Les classes plus simples, telles que L ou LQ, s’adaptent à des réponses plus douces, plus limitées et sont souvent plus sûres pour les petits ensembles de données. Des combinaisons plus complexes, telles que LQH ou LQH, peuvent capter des réponses écologiques plus souples, mais elles peuvent surpasser lorsque les enregistrements occurrence sont limités. Ce pipeline teste toutes les valeurs fournies ici et sélectionne la combinaison la plus performante en utilisant la méthode de sélection des paramètres configurée à l’étape MaxEnt. Les valeurs acceptées sont des combinaisons de L (linéaire), Q (quadratique), P (produit) ou H (hanche).
- **Multiplicateur de régularisation : ** Valeurs multiplicateur de régularisation à évaluer pour le réglage du modèle MaxEnt. Le multiplicateur de régularisation contrôle à quel point MaxEnt pénalise fortement la complexité du modèle. Des valeurs plus basses permettent un modèle plus souple qui peut s’adapter étroitement aux modèles locaux. Des valeurs plus élevées produisent un prédictions plus lisse et plus généralisé et réduisent le risque de surajustement. 
- **Type de partition : ** Méthode de partitionnement ENMeval utilisée pour évaluer les combinaisons de paramètres MaxEnt. Cette option contrôle comment ENMeval partitionne les données de présence et de fond tout en harmonisant les paramètres MaxEnt. 
  - `Block` : partitionne le emprise en quatre quadrants de taille égale et assigne des groupes par quadrant
  - `Checkerboard 1` : Génère le tableau de vérification à partir du zone d’étude et assigne les groupes en fonction du carré dans lequel les points tombent
  - `Checkerboard 2` : Similaire au checkerboard 1 mais fonctionne séparément pour occurrence et points d’arrière-plan
  - `Jackknife` : Ne divise pas le points d’arrière-plan en test et formation (les utilise tous), effectue une validation croisée (recommandé pour les petits ensembles de données seulement)
  - `Random k-fold` : Ne partitionne pas le points d’arrière-plan en test et formation, partitions se regroupent aléatoirement en un nombre spécifié d’utilisateurs (K) de bacs, et exécute le modèle k fois, avec chaque bac utilisé une fois comme test.
- **Nombre de plis : ** Nombre de plis pour la partition aléatoire k-fold MaxEnt lorsque type de partition = aléatoire k-fold.
- **Nombre d’exécutions : ** Le nombre de SDM à exécuter pour calculer l’intervalle de confiance à 95 % par validation croisée.

#### Étapes du pipeline

##### **1. Données d’entrée : tir d’occurrences de GBIF et chargement dans l’environnement couches**

Cette étape récupère les enregistrements occurrence pour les espèces cibles de GBIF et télécharge le prédicteur environnemental couches du catalogue GEO BON STAC. Le couches environnemental peut comprendre des variables climatiques, topographiques et de couverture terrestre utilisées pour caractériser la pertinence de l’habitat.
 
##### **2. Nettoyage des données d’entrée**

Cette étape nettoie les enregistrements GBIF par de multiples tests empiriques. Les prédicteurs environnementaux sont également sélectionnés pour la colinéarité, et les variables fortement corrélées sont éliminées pour réduire le surajustement du modèle.

##### **3. Génération de points d’arrière-plan**

Cette étape crée un ensemble de pseudo-absences (points d’arrière-plan) en utilisant l’une des cinq méthodes disponibles : aléatoire, inclusion tampon, pondéré raster, non pondéré raster, épaississement. 

##### **4. Configuration des données SDM**

Cette étape extrait les valeurs prédictives environnementales des espèces occurrence et des emplacements de fond et les combine en un ensemble de données de modélisation adapté à la modélisation de la répartition des espèces.
 
##### **5. Exécution du modèle MaxEnt**

 Cette étape exécute le SDM sur les données propres en utilisant l’algorithme MaxEnt en utilisant l’ENMeval package R (Kass et al. 2021). Le MaxEnt SDM est exécuté par 1\) partitionnant occurrence et points d’arrière-plan en sous-ensembles pour la formation et l’évaluation, 2\) construisant le modèle avec différents paramètres algorithmiques (modélisation), et 3\) évaluant leurs performances ([voir la vignette du paquet](https://jamiemkass.github.io/ENMeval/articles/ENMeval-2.0-vignette.html#partition)). Cette étape produit un prédictions spatial de l’habitat approprié dans le zone d’étude.
 
##### **6. Produire des estimations de l’incertitude**
 
 Cette étape calcule l’intervalle de confiance à 95 % à l’aide de techniques de piquage et de validation croisée.

#### Sorties du pipeline
Le pipeline crée le sorties suivant :

- **DOI de téléchargement GBIF : ** Un DOI permanent attribué à ce téléchargement de données GBIF spécifique. Doit être cité dans toute publication utilisant ces données — voir [Lignes directrices sur les citations de GBIF](https://www.gbif.org/citation-guidelines).
- **Liste taxons : ** taxons fourni au pipeline et utilisé pour la récupération GBIF occurrence et le montage du modèle.
- **Présences : ** Nettoyer les enregistrements GBIF occurrence qui ont passé les tests de nettoyage des coordonnées sélectionnés. Ces enregistrements sont utilisés comme points de présence dans le workflow SDM.
- **Prédicteurs environnementaux : ** Prédicteur GeoTIFF rasters conservé après filtrage de la colinéarité. Ce sont les variables environnementales utilisées pour adapter et projeter le modèle MaxEnt.
- **Prédictions : ** Capacité de l’habitat de MaxEnt prédiction raster installée en utilisant les paramètres du modèle sélectionné.
- **Variabilité de prédictions : ** La variabilité de la confiance de 95 % de chaque prédiction peut être vue sur une carte pour montrer l’incertitude.

### Exemples
[Voir un exemple de sortie ici](https://pipelines-results.geobon.org/viewer/_2025-10-16%3ESDM%3ESDM_maxEnt%3E78ed53b7ea6b96ef58008075a4dfb487)

### Références

Baston D (2025). exactextractr: Fast Extraction from Raster Datasets using Polygons. [doi:10.32614/CRAN.package.exactextractr](doi:10.32614/CRAN.package.exactextractr)

Elith, J., & Leathwick, J. R. (2009). Species Distribution Models: Ecological Explanation and Prediction Across Space and Time. Annual Review of Ecology, Evolution, and Systematics, 40(Volume 40, 2009), 677–697. https://doi.org/10.1146/annurev.ecolsys.110308.120159

Kass JM, Muscarella R, Galante PJ, Bohl CL, Pinilla-Buitrago GE, Boria RA, Soley-Guardia M, Anderson RP (2021). “ENMeval 2.0: Redesigned for customizable and reproducible modeling of species’ niches and distributions.” Methods in Ecology and Evolution, 12(9), 1602-1608. https://doi.org/10.1111/2041-210X.13628.

Peterson, A. T. (2001). Predicting Species’ Geographic Distributions Based on Ecological Niche Modeling. The Condor, 103(3), 599–605. [https://doi.org/10.1093/condor/103.3.599](https://doi.org/10.1093/condor/103.3.599)

Phillips, S. J., Dudík, M., Elith, J., Graham, C. H., Lehmann, A., Leathwick, J., & Ferrier, S. (2009). Sample selection bias and presence‐only distribution models: implications for background and pseudo‐absence data. Ecological applications, 19(1), 181-197. [https://doi.org/10.1890/07-2153.1](https://doi.org/10.1890/07-2153.1)

Vollering, J., Halvorsen, R., Auestad, I., & Rydgren, K. (2019). Bunching up the background betters bias in species distribution models. Ecography, 42(10), 1717-1727. [https://doi.org/10.1111/ecog.04503](https://doi.org/10.1111/ecog.04503)

## Arbres de régression boostés (BRT)

**Auteur(s):** [Michael D. Catchen](https://orcid.org/0000-0002-6506-6487)

**Statut de révision:** En développement

### Présentation

Ce document décrit la méthodologie derrière le pipeline BON in a Box pour l’utilisation de arbres de régression boostés (BRT) pour la modélisation de la distribution des espèces.

Ce pipeline construit un modèle pour prédire la distribution d’une espèce (un type de Variable essentielle de biodiversité), en utilisant les données occurrence du Système mondial d’information sur la biodiversité (GBIF) et les prédicteurs environnementaux d’un catalogue STAC arbitraire.

En particulier, ce pipeline utilise un modèle spécifique appelé arbre de régression boosté (BRT), un modèle d’apprentissage automatique qui a tendance à bien fonctionner avec les données spatiales. Les détails du fonctionnement d’un BRT sont dans la description du script clé dans le pipeline, [`fitBRT.jl`](../../scripts/SDM/BRT/fitBRT.md). Voir [`SDM_BRT.md`](./SDM_BRT.md) pour la documentation additionnelle sur les pipelines.

### Limites du pipeline

> [!IMPORTANT]
> L’utilisation de BRT pour s’adapter à un modèle de distribution des espèces nécessite * des données sur l’absence*. Pour la majorité des espèces où il n’existe pas de données sur l’absence, il existe diverses méthodes pour générer des pseudo-absences (AP) basées sur l’heuristique de l’espèce occurrence. Cependant, les caractéristiques de performance d’un ajustement SDM utilisant AP peuvent être très variables selon la méthode et les paramètres utilisés pour générer AP. Cela signifie que les résultats de BRT doivent être explicitement considérés en fonction de la façon dont AP a été généré, et l’analyse de sensibilité à différents AP est *hautement* encouragée.

### Exécution du pipeline

#### Entrées du pipeline

- **Espèces** : Le nom du taxon construit un modèle de répartition des espèces pour
- **Prédicteurs environnementaux** : Ensemble de prédicteurs environnementaux à utiliser
- **Système de coordonnées de référence** : Le système de coordonnées de référence à utiliser pour l’analyse
- **Emprise** : Le emprise pour l’analyse, donné dans le même système de coordonnées de référence que celui mentionné ci-dessus
- **GBIF Source de données** : source de données GBIF à utiliser
- **Année initiale** : la première année pour sélectionner occurrences
- **Année finale** : la dernière année pour sélectionner occurrences
- **Résolution spatiale** : la résolution spatiale de l’analyse en mètres
- **Masque** : masque de régions à ignorer
- **STAC URL** : l’URL du catalogue STAC où les prédicteurs environnementaux sont hébergés

#### Étapes du pipeline

```mermaid
flowchart LR
    a{input species} --> b[Load GBIF Occurrences]
    c{input bounding box} --> b
    d{input layers} --> e[Load Layers from STAC]
    c --> e
    b --> f[Clean presences]
    f --> g[Generate Pseudoabsences]
    c --> g
    g --> h[Fit BRT]
    e --> h
    h --> i(predicted sdm)
    h --> j(uncertainty map)
    c --> k[create water mask]
    h --> l[model fit statistics]
    h --> m[diagnostic plots]
    k --> h
```

#### Sorties du pipeline

- **Prédicté SDM** : carte du score occurrence prévu à chaque emplacement
- **SDM Incertitude** : carte de l’incertitude relative du SDM à chaque emplacement
- **Statistiques d’ajustement** : décrit différentes mesures de la qualité du modèle sur l’ensemble d’essai
- **Pseudoabsences** : lieux générés où l’on suppose qu’il n’y a pas d’espèce, d’après les huéristiques.
- **Carte de répartition** : aire de répartition de l’espèce, calculé en déterminant le SDM prévu au seuil optimal (défini comme le seuil le maximise le coefficient de corrélation de Matthew)
- **Espace environnemental** : diagnostic **corners graphique** des emplacements de occurrences et pseudo-absences dans l’espace environmental
- **Courbe tournante** : diagnostic **courbe de réglage** graphique de la valeur du coefficient de corrélation de Matthew sur diverses valeurs de seuil entre 0 et 1.
- **Présences** : données occurrence nettoyées après nettoyage
- **DOI du téléchargement GBIF**

### Exemples

[Voir un exemple sortie du pipeline ici](https://pipelines-results.geobon.org/viewer/_2025-10-16%3ESDM%3ESDM_BRT%3E933ca049e112ab67db9711517e6ee30a)

## ewlgcpSDM (mapSpecies)

**Auteur(s):** [François Rousseu](https://orcid.org/0000-0002-2400-2479), [Guillaume Blanchet](https://orcid.org/0000-0001-5149-2488), [Dominique Gravel](https://orcid.org/0000-0002-4498-7076)

**Statut de révision:** En développement

### Présentation
La méthode de modélisation de la distribution des espèces fournie dans le paquet ewlgcpSDM (Processus de Cox Log-Gaussian Weighted Efffort) est basée sur les processus de points spatiaux et les observations de présence seulement. Il met en œuvre la méthode proposée par Simpson et al. (2016) pour estimer les processus log-Gaussian Cox à l’aide de l’INLA (Rue et al. 2009) et de l’approche SPDE (Lindgren et al. 2009). Le modèle repose sur une grille discrète (le maillage) de résolution arbitraire pour approximer la composante spatiale du modèle. La méthode proposée dans ewlgcpSDM comporte trois aspects clés pour la modélisation de la répartition des espèces, à savoir :

- une composante spatiale qui peut aider à tenir compte de la variation des intensités relatives non expliquées par les prédicteurs
- un ajustement pondéré en fonction de l’effort analogue à la sélection des antécédents des groupes cibles (Phillips et al., 2009)
- une combinaison d’incertitude prédiction basée sur le modèle couches grâce à l’approche bayésienne utilisée par INLA

### Limites du pipeline

La version actuelle du pipeline ne fait pas appel à la composante spatiale, mais il reste encore beaucoup à faire pour permettre à la composante spatiale de fonctionner correctement. La version actuelle du pipeline correspond donc à un procédé de point de Poisson inhomogène pondéré en fonction de l’effort.

### Exécution du pipeline

Le pipeline est utilisé pour exécuter un SDM pour un ensemble d’espèces dans une région donnée et en utilisant un ensemble de prédicteurs environnementaux. Certaines entrées doivent encore être ajoutées à la liste des entrées requises par l’utilisateur. Actuellement, le pipeline réutilise principalement les mêmes intrants que le pipeline MaxEnt, à savoir :

#### Entrées du pipeline

- **Liste taxons : ** L’utilisateur peut spécifier l’espèce (ou plusieurs espèces) qui l’intéressent.
- **Emprise** : L’utilisateur peut spécifier le emprise où il souhaite prévoir la distribution (les unités doivent être dans le SCR choisi).
- **Système de projection** : L’utilisateur peut spécifier un système de projection.
- **Source des données** : L’utilisateur peut tirer des espèces de occurrences en utilisant l’API GBIF ou de GBIF sur l’ordinateur planétaire.
- \*\*Environmental couches : L’utilisateur spécifie le couches environnemental qu’il veut inclure dans le modèle de distribution des espèces, tiré d’un catalogue STAC.
- **Minimum et année maximale** : L’utilisateur peut spécifier la plage d’année pour laquelle il souhaite tirer des observations GBIF.
- **Méthode de référence** : L’utilisateur choisit une méthode pour échantillonner points d’arrière-plan (pseudo absences) dans un menu déroulant
- **Nombre de points d’arrière-plan** : L’utilisateur spécifie le nombre de points d’arrière-plan à utiliser
- **Nombre de blocs** : Nombre de blocs de validation croisée utilisés pour calculer les mesures de performance prédictive (non encore mises en œuvre).
- **Masque** : Si l’utilisateur ne s’intéresse qu’à un pays donné ou à zone d’étude, il peut télécharger un polygone et le pipeline ne produira les résultats que dans cette zone.
- **Résolution spatiale** : La résolution spatiale des prédicteurs utilisés

#### Sorties du pipeline

Le pipeline crée le sorties suivant :

- **Prédictions** : intensité du modèle prédictions (analogue aux densités relatives)
- **Liste des espèces : ** liste des espèces pour lesquelles le modèle a été exécuté
- **Présences : ** Observations GBIF utilisées pour le modèle
- **Incertitude : ** une liste de raster couches avec sorties du modèle et incertitudes (p. ex. intervalle crédible de 95 %, écart type, composante spatiale, etc.)
- **Plage CI : ** différence entre la limite supérieure (0,975) et la limite inférieure (0,025)
- **Prédicteurs environnementaux : ** couches utilisé comme prédicteurs
- **Contexte : ** points d’arrière-plan utilisé pour la pondération de l’effort
- **Dmesh : ** double maillage utilisé par le modèle SDM (mesh INLA)
- **DOI de téléchargement GBIF : ** Utilisé pour citer des données téléchargées.

### Exemples

[Voir un exemple sortie du pipeline ici](https://pipelines-results.geobon.org/viewer/_2025-10-16%3ESDM%3ESDM_ewlgcp%3Edfbdc18c5e923c2a9fa426efc502843c)

### Références
Lindgren, F., Rue, H., and Lindström, J. 2011. An explicit link between Gaussian fields and Gaussian Markov random fields: the stochastic partial differential equation approach. Journal of the Royal Statistical Society Series B: Statistical Methodology, 73(4): 423-498.

Phillips, S. J., Dudík, M., Elith, J., Graham, C. H., Lehmann, A., Leathwick, J. and Ferrier, S. 2009. Sample selection bias and presence-only distribution models: implications for background and pseudo-absence data. Ecological Applications, 19(1): 181-197, https://doi.org/10.1890/07-2153.1

Rue, H., Martino, S. and Chopin, N. 2009. Approximate Bayesian Inference for Latent Gaussian models by using Integrated Nested Laplace Approximations, Journal of the Royal Statistical Society Series B: Statistical Methodology, 71(2): 319–392, https://doi.org/10.1111/j.1467-9868.2008.00700.x

Simpson, D., Illian, J. B., Lindgren, F., Sørbye, S. H. and H. Rue. 2016. Going off grid: computationally efficient inference for log-Gaussian Cox processes, Biometrika 103(1): 49–70, https://doi.org/10.1093/biomet/asv064
