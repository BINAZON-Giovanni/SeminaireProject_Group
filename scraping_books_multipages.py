# scraping_books_multipages.py
# Installer BeautifulSoup
# pip install beautifulsoup4

# Bibliothèque pour envoyer des requêtes HTTP (aller chercher une page web)
import requests
# Bibliothèque pour analyser et parcourir le HTML
from bs4 import BeautifulSoup
# Bibliothèque pour écrire dans un fichier CSV
import csv                                                            

# Modèle d'adresse des pages : {} sera remplacé par le numéro de page
base_url = "https://books.toscrape.com/catalogue/page-{}.html"        

# Liste vide qui va contenir les données finales (titre, prix, disponibilité)
results = []
# Numéro de la page en cours
page = 1                                                              

# Boucle qui tourne tant qu'on trouve des pages
while True:                                                           
    # Construction de l'adresse de la page : page-1.html, page-2.html...
    url = base_url.format(page)                                       
    print(f"Page {page} : {url}")                                     

    # Envoi d'une requête HTTP pour récupérer le contenu de la page
    response = requests.get(url)

    # Si la page n'existe pas (erreur 404), on a fini : on sort de la boucle
    if response.status_code != 200:                                   
        break                                                         

    response.encoding = "utf-8"   # pour que le symbole £ s'affiche bien

    # Contenu HTML brut de la page
    html = response.text
    # Création d'un objet BeautifulSoup pour analyser le HTML
    soup = BeautifulSoup(html, "html.parser")

    # Recherche de tous les livres de la page
    books = soup.find_all("article", class_="product_pod")

    # Boucle sur chaque livre trouvé sur la page
    for book in books:
        # Récupération du titre du livre
        title = book.h3.a["title"]
        # Récupération du prix du livre
        price = book.find("p", class_="price_color").text
        # Récupération de la disponibilité
        availability = book.find("p", class_="instock availability").text.strip()

        # Ajout des informations du livre dans la liste results
        results.append({
            "titre": title,
            "prix": price,
            "disponibilite": availability
        })

    # Passage à la page suivante
    page += 1                                                         

# Enregistrement de tous les résultats dans un fichier CSV           
with open("livres.csv", "w", newline="", encoding="utf-8-sig") as fichier:
    writer = csv.DictWriter(fichier, fieldnames=["titre", "prix", "disponibilite"])
    writer.writeheader()       # ligne d'en-tête : titre, prix, disponibilite
    writer.writerows(results)  # une ligne par livre

print(f"{len(results)} livres enregistrés dans livres.csv")          