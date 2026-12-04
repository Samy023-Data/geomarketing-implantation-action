# Étude Géomarketing — Stratégie d'implantation de magasins Action

<!-- PORTFOLIO-HIGHLIGHTS:START -->
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-INSEE%20IRIS-150458?logo=pandas&logoColor=white) ![SIG](https://img.shields.io/badge/G%C3%A9omarketing-Scoring%20Multi--Crit%C3%A8res-10B981)

## Chiffres clés (Scoring INSEE à la maille IRIS)

| Indicateur | Valeur mesurée |
|---|---|
| **Couverture géographique** | **8 833 zones IRIS** analysées sur **21 départements** |
| **Zones prioritaires (Score 8–9 / 9)** | **4 339 IRIS** (**49,1 %**), dont **4 221 IRIS au score maximal 9/9** |
| **1ᵉʳ département en potentiel** | **Bouches-du-Rhône (`13`)** avec **783 zones IRIS prioritaires** |
| **Contraste socio-démographique clé** | Part diplômés Bac+2 et + : **17,4 %** dans les IRIS prioritaires vs **54,2 %** en moyenne globale *(cohérent avec le ciblage discount)* · Actifs 25–54 ans : **65,3 %** vs **64,0 %** |

## Aperçu visuel (Distribution des scores & Profil cible)

![Distribution du score final et top départements prioritaires](images/distribution_scores_iris.png)

> **Ce que ce graphique prouve :** Le scoring multi-critères par quartiles segmente nettement les **8 833 zones IRIS** entre zones peu alignées (score ≤ 5) et bassins à fort potentiel (score 8–9/9). **Conclusion :** **4 339 IRIS** ressortent prioritaires avec une forte concentration dans les **Bouches-du-Rhône (`13`, 783 IRIS)**, les **Alpes-Maritimes (`06`)** et le **Calvados (`14`)**, ce qui permet de cibler les études de terrain en priorité sur ces territoires.

![Comparaison du profil socio-démographique des IRIS prioritaires](images/profil_cible_action.png)

> **Ce que ce graphique prouve :** Contrôle de cohérence métier entre les zones retenues par le score (vert) et la moyenne nationale (gris). **Conclusion :** Les IRIS prioritaires cumulent une part d'actifs 25–54 ans légèrement supérieure (**65,3 %** vs 64,0 %) et une part de diplômés Bac+2 nettement plus faible (**17,4 %** vs 54,2 %), confirmant que le score capture fidèlement le cœur de cible *discount* / classes moyennes de l'enseigne.
<!-- PORTFOLIO-HIGHLIGHTS:END -->


Projet d'analyse géomarketing et SIG basé sur les données socio-démographiques **INSEE à la maille IRIS**, visant à prioriser les zones géographiques les plus adaptées à l'ouverture de points de vente de l'enseigne discount **Action**.

## Méthodologie de scoring

À partir du positionnement de l'enseigne (prix bas, clientèle large orientée classes moyennes / CSP-, actifs 25–54 ans, forte part féminine), chaque zone **IRIS** reçoit un **Score Final sur 9** construit par quartiles à partir de 3 sous-scores :

1. **`Score_Act_Client`** : dynamisme de la population active (25–54 ans).
2. **`Score_Niveau_Bac`** : poids de la population non scolarisée de niveau inférieur ou égal à Bac+2.
3. **`Score_Fem`** : part et volume des femmes de 25–54 ans.

> **Exploitation cartographique (QGIS) :** la table scorée s'associe directement à la couche vectorielle **IGN `CONTOURS-IRIS`** sur fond **OpenStreetMap** via la clé `IRIS`, permettant une visualisation choroplèthe par commune ou arrondissement (ex. appliquée sur l'Île-de-France : Paris 15e, Paris 4e et Gennevilliers).

## Périmètre du jeu de données fourni

Le fichier nettoyé `data/iris_scoring_action.csv` (UTF-8, 21 colonnes, colonnes brouillon Excel supprimées) regroupe **8 833 zones IRIS réparties sur 21 départements français** (`01` à `19`, `21`, `974`).

| Département | IRIS analysés | Zones Score 9/9 | Part 9/9 | Score moyen | Population 25–54 ans |
| :--- | :-: | :-: | :-: | :-: | :-: |
| **13 — Bouches-du-Rhône** | 829 | **780** | 94,1 % | 8,72 | 1 027 624 |
| **06 — Alpes-Maritimes** | 500 | **427** | 85,4 % | 8,25 | 543 329 |
| **14 — Calvados** | 656 | **329** | 50,2 % | 6,60 | 338 074 |
| **01 — Ain** | 448 | **325** | 72,5 % | 7,83 | 341 994 |
| **17 — Charente-Maritime** | 542 | **314** | 57,9 % | 7,14 | 312 077 |

## Structure du dépôt

```text
geomarketing-implantation-action/
├── analyse_geomarketing.ipynb     # Notebook Pandas/Matplotlib (Colab-ready)
├── src/
│   └── analyse_geomarketing.py    # Script CLI autonome (Python 3 stdlib, 0 dépendance)
├── data/
│   └── iris_scoring_action.csv    # Données IRIS nettoyées (UTF-8, 8 833 lignes)
├── requirements.txt
├── .gitignore
└── README.md
```

## Exécution rapide

### 1. Script CLI (sans aucune dépendance externe)
```bash
# Résumé global et top 10 des départements / IRIS
python3 src/analyse_geomarketing.py

# Focus sur un département précis (ex. Bouches-du-Rhône)
python3 src/analyse_geomarketing.py --dep 13 --top 15
```

### 2. Notebook Jupyter / Google Colab
```bash
pip install -r requirements.txt
jupyter notebook analyse_geomarketing.ipynb
```
