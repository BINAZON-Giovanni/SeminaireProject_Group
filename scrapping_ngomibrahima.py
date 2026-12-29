# scraping_books.py
# Installer BeautifulSoup
# pip install beautifulsoup4

# Bibliothèque pour envoyer des requêtes HTTP (aller chercher une page web)
import requests

# Bibliothèque pour analyser et parcourir le HTML
from bs4 import BeautifulSoup

# URL du site de test
url = "https://books.toscrape.com/"

# Envoi d'une requête HTTP pour récupérer le contenu de la page
response = requests.get(url)
response.encoding = "utf-8"   # ajout : pour que le symbole £ s'affiche bien

# Contenu HTML brut de la page
html = response.text

# Création d'un objet BeautifulSoup pour analyser le HTML
# "html.parser" indique le moteur d'analyse utilisé
soup = BeautifulSoup(html, "html.parser")

# ----- Suite à écrire : extraction des livres -----

# Chaque livre est dans une balise <article class="product_pod">
livres = soup.find_all("article", class_="product_pod")

# Liste structurée qui contiendra un dictionnaire par livre
resultats = []

for livre in livres:
    titre = livre.find("h3").find("a")["title"]
    prix = livre.find("p", class_="price_color").text
    dispo = livre.find("p", class_="availability").text.strip()

    resultats.append({"titre": titre, "prix": prix, "disponibilite": dispo})

# Affichage du résultat
for r in resultats:
    print(f"{r['titre']} | {r['prix']} | {r['disponibilite']}")

print(f"\n{len(resultats)} livres récupérés.")