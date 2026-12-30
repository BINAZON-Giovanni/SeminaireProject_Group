# scraping_bandofboats.py
# Récupère les annonces de bateaux (toutes marques) sur bandofboats.com et les enregistre dans un fichier CSV.
# Version 4 : 5 catégories, et les "annonces boostées" (affichées dans toutes les catégories) sont retirées.

# Bibliothèque pour envoyer des requêtes HTTP (aller chercher une page web)
import requests
# Bibliothèque pour analyser et parcourir le HTML
from bs4 import BeautifulSoup
# Bibliothèque pour écrire dans un fichier CSV
import csv
# Bibliothèque pour faire une pause entre deux pages
import time
# Bibliothèque pour connaître la date du jour
from datetime import date

# CHANGEMENT 8 : une adresse par catégorie de bateau
# À REMPLIR : sur bandofboats.com (version anglaise, avec /en/ dans l'adresse),
# choisissez une catégorie dans les filtres, puis copiez l'adresse de la page ici.
# À gauche : le nom qu'on veut dans la colonne "categorie". À droite : l'adresse copiée.
categories = {
    "voilier monocoque": "https://www.bandofboats.com/en/boats-for-sale?price_min=&price_max=&ref%5B%5D=c%3A9&ref%5B%5D=t%3A37&ref%5B%5D=t%3A39&ref%5B%5D=t%3A40&ref%5B%5D=t%3A41&ref%5B%5D=t%3A42&ref%5B%5D=t%3A43&ref%5B%5D=t%3A44&loa_min=&loa_max=&year_min=&year_max=&boat_geo_type=&boat_geo_region=&boat_geo_lat=&boat_geo_lon=&boat_geo_rad=100&boat_geo_text=&horse_power_min=&horse_power_max=&hours_min=&hours_max=&beam_min=&beam_max=&cabins_min=&cabins_max=&berths_min=&berths_max=&draft_min=&draft_max=&air_draft_min=&air_draft_max=",
    "voilier multicoque": "https://www.bandofboats.com/en/boats-for-sale?price_min=&price_max=&ref%5B%5D=c%3A10&ref%5B%5D=t%3A45&ref%5B%5D=t%3A46&loa_min=&loa_max=&year_min=&year_max=&boat_geo_type=&boat_geo_region=&boat_geo_lat=&boat_geo_lon=&boat_geo_rad=100&boat_geo_text=&horse_power_min=&horse_power_max=&hours_min=&hours_max=&beam_min=&beam_max=&cabins_min=&cabins_max=&berths_min=&berths_max=&draft_min=&draft_max=&air_draft_min=&air_draft_max=",
    "bateau à cabine":       "https://www.bandofboats.com/en/boats-for-sale?price_min=&price_max=&ref%5B%5D=c%3A1&ref%5B%5D=t%3A8&ref%5B%5D=t%3A12&ref%5B%5D=t%3A10&ref%5B%5D=t%3A11&ref%5B%5D=t%3A9&ref%5B%5D=t%3A20&ref%5B%5D=t%3A21&ref%5B%5D=t%3A14&ref%5B%5D=t%3A22&loa_min=&loa_max=&year_min=&year_max=&boat_geo_type=&boat_geo_region=&boat_geo_lat=&boat_geo_lon=&boat_geo_rad=100&boat_geo_text=&horse_power_min=&horse_power_max=&hours_min=&hours_max=&beam_min=&beam_max=&cabins_min=&cabins_max=&berths_min=&berths_max=&draft_min=&draft_max=&air_draft_min=&air_draft_max=",
    "bateau open"    :     "https://www.bandofboats.com/en/boats-for-sale?price_min=&price_max=&ref%5B%5D=c%3A3&ref%5B%5D=t%3A5&ref%5B%5D=t%3A25&ref%5B%5D=t%3A7&ref%5B%5D=t%3A26&ref%5B%5D=t%3A16&ref%5B%5D=t%3A27&ref%5B%5D=t%3A28&loa_min=&loa_max=&year_min=&year_max=&boat_geo_type=&boat_geo_region=&boat_geo_lat=&boat_geo_lon=&boat_geo_rad=100&boat_geo_text=&horse_power_min=&horse_power_max=&hours_min=&hours_max=&beam_min=&beam_max=&cabins_min=&cabins_max=&berths_min=&berths_max=&draft_min=&draft_max=&air_draft_min=&air_draft_max=",
    "yacht à moteur":    "https://www.bandofboats.com/en/boats-for-sale?price_min=&price_max=&ref%5B%5D=c%3A2&ref%5B%5D=t%3A23&ref%5B%5D=t%3A13&ref%5B%5D=t%3A24&loa_min=&loa_max=&year_min=&year_max=&boat_geo_type=&boat_geo_region=&boat_geo_lat=&boat_geo_lon=&boat_geo_rad=100&boat_geo_text=&horse_power_min=&horse_power_max=&hours_min=&hours_max=&beam_min=&beam_max=&cabins_min=&cabins_max=&berths_min=&berths_max=&air_draft_min=&air_draft_max=",
}

# On se présente comme un navigateur
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) projet-etudiant"}

# Nombre de pages à lire PAR CATÉGORIE (33 annonces par page)
# CHANGEMENT 1 : avant on avait 3 pages, ce qui donnait seulement 90 bateaux
nb_pages = 15     

# CHANGEMENT 2 : la date du jour, pour savoir quand les données ont été collectées
date_collecte = str(date.today())        

# Liste vide qui va contenir tous les bateaux
results = []

# CHANGEMENT 3 : pour chaque numéro d'annonce, la liste des catégories où on l'a vu.
# Les "annonces boostées" sont affichées par le site dans TOUTES les catégories :
# on ne peut donc pas savoir leur vraie catégorie. On les retirera à la fin.
categories_vues = {}

# Boucle sur les 5 catégories
for categorie in categories:
    base_url = categories[categorie]
    print("=== Catégorie :", categorie, "===")

    # Boucle sur les pages : page 1, page 2, page 3
    for page in range(1, nb_pages + 1):
        # Si l'adresse contient déjà un "?", on ajoute la page avec "&"
        if "?" in base_url:
            url = base_url + "&page=" + str(page)
        else:
            url = base_url + "?page=" + str(page)
        print("Lecture de la page", page, ":", url)

        # Envoi de la requête et lecture du HTML
        response = requests.get(url, headers=headers)

        # CHANGEMENT 4 : si le site ne répond pas correctement, on s'arrête
        if response.status_code != 200:
            print("Arrêt : le site a répondu", response.status_code)
            break

        response.encoding = "utf-8"
        html = response.text
        soup = BeautifulSoup(html, "html.parser")

        # Chaque bateau est dans une balise <div class="search-card-result">
        boats = soup.find_all("div", class_="search-card-result")

        # CHANGEMENT 5 : si la page ne contient plus de bateaux, on est arrivé à la fin
        if len(boats) == 0:
            print("Plus de bateaux : fin des pages")
            break

        # Boucle sur chaque bateau de la page
        for boat in boats:

            # 1. Le lien et le numéro de l'annonce
            lien = boat.find("a", class_="stretched-link")["href"]   # "/en/boats-for-sale/202277"
            numero = lien.split("/")[-1]                               # "202277"

            # Bateau jamais vu : on note sa catégorie et on le garde
            if numero not in categories_vues:
                categories_vues[numero] = [categorie]
            # Bateau déjà vu dans une AUTRE catégorie : c'est une annonce boostée
            elif categorie not in categories_vues[numero]:
                categories_vues[numero].append(categorie)
                continue
            # Bateau déjà vu dans la même catégorie : doublon, on passe
            else:
                continue

            # 2. Le titre : nom du bateau, puis année, état et lieu
            titre = boat.find("div", class_="search-card-content-title")
            modele = titre.find("h3").text.strip()

            # CHANGEMENT 6 : la marque = le premier mot du titre ("BENETEAU Antares 9" -> "BENETEAU")
            marque = modele.split(" ")[0]

            infos = []                       # on va y mettre : année, état, lieu
            for span in titre.find_all("span"):
                texte = span.text.strip()
                if texte != "":              # on ignore les petits points de séparation (vides)
                    infos.append(texte)

            annee = ""
            etat = ""
            lieu = ""
            if len(infos) >= 1:
                annee = infos[0]
            if len(infos) >= 2:
                etat = infos[1]
            if len(infos) >= 3:
                lieu = infos[2]

            # 3. Les caractéristiques : "Total length : 11.9m | Beam : 6.5m | ..."
            longueur = ""
            largeur = ""
            couchages = ""
            puissance = ""
            type_moteur = ""
            bloc = boat.find("div", class_="search-card-content-characteristics")
            if bloc is not None:
                texte_bloc = bloc.get_text("|")          # on met un "|" entre chaque morceau de texte
                for morceau in texte_bloc.split("|"):
                    if ":" in morceau:
                        nom = morceau.split(":")[0].strip()     # "Total length"
                        valeur = morceau.split(":")[1].strip()  # "11.9m"
                        if nom == "Total length":
                            longueur = valeur
                        if nom == "Beam":
                            largeur = valeur
                        if nom == "Total number of berths":
                            couchages = valeur
                        if nom == "Power":
                            puissance = valeur
                        if nom == "Type of engine":
                            type_moteur = valeur

            # 4. Le prix
            # CHANGEMENT 7 : certaines annonces n'affichent pas de prix ("prix sur demande")
            # Dans ce cas, on laisse le prix vide au lieu de faire planter le programme
            prix = ""
            bloc_prix = boat.find("div", class_="font-price")
            if bloc_prix is not None:
                prix = " ".join(bloc_prix.text.split())

            # On ne récupère PAS le nom du vendeur (donnée personnelle, CNIL)

            # Ajout du bateau dans la liste results
            results.append({
                "id": numero,
                "marque": marque,
                "modele": modele,
                "annee": annee,
                "etat": etat,
                "localisation": lieu,
                "longueur": longueur,
                "largeur": largeur,
                "couchages": couchages,
                "puissance": puissance,
                "type_moteur": type_moteur,
                "prix": prix,
                "lien": "https://www.bandofboats.com" + lien,
                "date_collecte": date_collecte,
                "categorie": categorie,
            })

        # Pause de 3 secondes pour ne pas surcharger le site
        time.sleep(3)

# CHANGEMENT 9 : on retire les annonces boostées (vues dans plusieurs catégories)
avant = len(results)
results = [b for b in results if len(categories_vues[b["id"]]) == 1]
print(avant - len(results), "annonces boostées retirées (vues dans plusieurs catégories)")

# Enregistrement de tous les bateaux dans le fichier CSV
with open(r"C:\Users\Dell\Downloads\bateaux_brut.csv", "w", newline="", encoding="utf-8-sig") as fichier:
    writer = csv.DictWriter(fichier, fieldnames=["id", "marque", "modele", "annee", "etat", "localisation",
                                                 "longueur", "largeur", "couchages", "puissance",
                                                 "type_moteur", "prix", "lien",
                                                 "date_collecte", "categorie"])
    writer.writeheader()
    writer.writerows(results)

print(len(results), "bateaux enregistrés dans bateaux_brut.csv")