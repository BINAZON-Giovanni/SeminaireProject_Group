# Projet Bateaux – Séminaire professionnel (Groupe 3)

Projet de groupe : **collecter des annonces de bateaux à vendre sur un site web (web scraping), contrôler et nettoyer les données, puis les analyser dans un dashboard.**

- **Site étudié :** [bandofboats.com](https://www.bandofboats.com) (version anglaise)
- **Outils :** Python (requests, BeautifulSoup, pandas), SQLite, Looker Studio, GitHub, Trello
- **Date de collecte de la base finale :** 23/12/2026
- **Rendu :** janvier 2027

---

## 1. Organisation du dépôt

```
├── README.md                 présentation du projet (ce fichier)
├── scripts/                  code de collecte (scraping)
├── notebooks/                nettoyage des données (Jupyter)
├── data/
│   ├── brut/                 données telles que collectées
│   └── propre/               base finale nettoyée (CSV, Excel, SQLite)
├── docs/                     contrôle qualité, journaux, décisions, comptes rendus
└── archive_v1/               première version de la base (900 bateaux), gardée pour l'historique
```

## 2. Les étapes du projet

| Étape | Ce qui a été fait | Fichiers |
|---|---|---|
| 1. Choix du site | Plusieurs sites testés ; certains refusent les robots (erreur 403). Choix de bandofboats.com. | `docs/journal_decisions.md` |
| 2. Collecte (scraping) | Lecture des pages de résultats, 5 catégories de bateaux, pause de 3 s entre deux pages, aucun nom de vendeur collecté (données personnelles). | `scripts/scraping_bandofboats.py` |
| 3. Contrôle qualité | Vérification colonne par colonne : cases vides, valeurs impossibles, doublons possibles. | `docs/controle_qualite_base_v2.xlsx` |
| 4. Nettoyage | Conversion en nombres, harmonisation, correction des valeurs vérifiées sur le site, journal de chaque correction. | `notebooks/` , `docs/journaux/` |
| 5. Base finale | 2 218 bateaux, 19 colonnes, en CSV, Excel et SQLite. | `data/propre/` |
| 6. Analyse | Dashboard Looker Studio. | (lien à ajouter) |

## 3. La base finale

**2 218 bateaux**, répartis en 5 catégories :

| Catégorie | Bateaux |
|---|---|
| voilier monocoque | 450 |
| voilier multicoque (catamaran, trimaran) | 450 |
| bateau à cabine | 448 |
| bateau open | 451 |
| yacht à moteur | 419 |

**Colonnes :** id, marque, modele, annee, age, etat, ville, pays, longueur (m), largeur (m), couchages, puissance (cv), type_moteur, prix (€), taxe (HT/TTC), prix_par_metre (€/m), lien, date_collecte, categorie.

## 4. Règles et choix importants

- **On n'invente jamais une valeur.** Une valeur impossible ou non vérifiable devient une case vide.
- **Les cases vides sont gardées.** Python et Looker Studio les ignorent dans les moyennes. Les remplacer par 0 fausserait les résultats.
- **Les cases vides dépendent de la catégorie :** un voilier n'a pas de puissance moteur renseignée ; le site n'affiche ni puissance ni couchages pour les bateaux open. Ce ne sont pas des erreurs.
- **HT et TTC sont séparés** (colonne `taxe`) : on ne mélange pas les deux dans une moyenne.
- **Les annonces « boostées »**, affichées par le site dans toutes les catégories, ont été retirées, car leur vraie catégorie est inconnue.
- **Les doublons possibles** (même bateau publié par plusieurs agences) sont listés et vérifiés dans `docs/journaux/`.

## 5. Limites

- **450 bateaux par catégorie** : c'est un choix de collecte, pas la réalité du marché. On compare les catégories entre elles, sans conclure sur leur part du marché.
- **Prix « sur demande »** : 85 bateaux sans prix, surtout des yachts.
- Les données dépendent de ce que les vendeurs ont saisi (fautes de frappe, informations manquantes).
- Le site demande une autorisation pour la collecte automatique (robots.txt) : la collecte a été faite dans un cadre pédagogique, à faible fréquence.

## 6. L'équipe

| Membre | Rôle |
|---|---|
| Giovanni BINAZON | Administrateur du dépôt GitHub et du tableau Trello |
| NGOM Ibrahima | Scrum Master : organisation, suivi Trello, proposition de la base et du script de collecte, contrôle qualité (avec Mamadou Yaya DIALLO) |
| Mamadou Yaya DIALLO | Contrôle qualité (avec Ibrahima) |
| Cherifa Amir | Collecte des données (scraping) |
| Mohamed El Hafedh Ejiwen | Data engineer : nettoyage, base SQLite |
| Grâce AGBODJOGBE | Visualisation, dashboard |
| Ismaila Barry | Visualisation, dashboard |

*(Rôles à faire valider par chaque membre.)*

## 7. Relancer le projet

```bash
pip install requests beautifulsoup4 pandas openpyxl
python scripts/scraping_bandofboats.py      # crée le fichier brut
# puis ouvrir le notebook de nettoyage dans notebooks/ et faire « Run All »
```

## Dashboard interactif (Looker Studio)
[Voir le Dashboard Band of Boats sur Looker Studio](https://datastudio.google.com/reporting/50fcd1b3-f3e1-4142-adbe-69fb22eb53a8)

