# Journal des décisions – Projet Bateaux (Groupe 3)

Rédigé par : NGOM Ibrahima (Scrum Master)

Chaque décision importante du projet, avec sa date, sa raison et qui l'a prise.

| Date | Décision | Pourquoi | Décidé par |
|---|---|---|---|
| 15/12/2026 | Choix du site **bandofboats.com** | Les autres sites testés refusent les robots (erreur 403) ou étaient déjà pris par d'autres groupes. | Équipe |
| 15/12/2026 | **Ne pas collecter le nom des vendeurs** | Donnée personnelle (règles CNIL). | Équipe |
| 17/12/2026 | Abandon de la première base (Beneteau uniquement, 337 lignes) | Une seule marque : analyse trop limitée. | Ibrahima et Chérifa |
| 17/12/2026 | Nouvelle base : 900 bateaux, toutes marques, 2 catégories (voilier / bateau à moteur) | Plus de données, avec id, lien, date de collecte et catégorie. | Ibrahima et Chérifa |
| 21/12/2026 | Contrôle qualité de la base de 900 bateaux | Repérer les vides, les valeurs impossibles et les doublons avant le nettoyage. | Ibrahima et Yaya |
| 21/12/2026 | Doublon du Cap Camarat (202310 / 202278) : **on garde les deux** | Même bateau publié par deux vendeurs différents ; 1 bateau sur 900. | Mohamed, validé en équipe |
| 22/12/2026 | **Augmenter le nombre de données et le nombre de catégories** | Analyse plus riche et plus pertinente. | Équipe (réunion du 22/12) |
| 23/12/2026 | **Ne pas supprimer les colonnes puissance et type de moteur**, malgré environ 65 % de vides | Les vides viennent surtout des voiliers (pas de moteur affiché). Chez les bateaux à cabine, la puissance est remplie à 92 %. | Proposition du Scrum Master |
| 23/12/2026 | **5 catégories** : voilier monocoque, voilier multicoque, bateau à cabine, bateau open, yacht à moteur | Familles bien différentes, chacune avec plus de 400 bateaux sur le site. Les sous-types trop petits (Yawl, 13 bateaux) sont écartés. | Ibrahima |
| 23/12/2026 | Retrait des **annonces boostées** | Le site les affiche dans toutes les catégories : leur vraie catégorie est inconnue. | Ibrahima |
| 23/12/2026 | Base finale v2 : **2 218 bateaux** | Collecte du 23/12/2026, environ 450 bateaux par catégorie. | Équipe |
| 23/12/2026 | **Garder les cases vides** (pas de 0, pas de texte « NA ») | Les calculs ignorent les vides ; un 0 fausserait les moyennes. Supprimer les lignes incomplètes ne laisserait que 323 bateaux. | Ibrahima et Mohamed, à valider en équipe |
| 24/12/2026 | Marques relues sur le site ; types de bateaux (KETCH, YACHT…) → « Non précisée » | Le script prenait le 1er mot du titre comme marque. | Mohamed |
| à décider | 4 « Dufour 48 » classés en multicoque | Largeur de monocoque (4,4 à 4,85 m). Proposition : les reclasser en monocoque. | Équipe |
| à décider | Doublons « même bateau probable » (18 groupes) | Même bateau publié par plusieurs agences. Proposition : garder une annonce par groupe. | Équipe |

## Limites connues

- 450 bateaux par catégorie : c'est un choix de collecte, qui ne reflète pas le marché réel.
- Prix HT et TTC mélangés sur le site : séparés dans la colonne `taxe`.
- 85 bateaux sans prix (« prix sur demande »), surtout des yachts.
