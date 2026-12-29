      # scraping_quotes.py
# Bibliothèque pour envoyer des requêtes HTTP (aller chercher une page web)
import requests
# Bibliothèque pour analyser et parcourir le HTML
from bs4 import BeautifulSoup

# URL du site de test
url = "https://quotes.toscrape.com/"

# Envoi d'une requête HTTP pour récupérer le contenu de la page
response = requests.get(url)
response.encoding = "utf-8"

# Contenu HTML brut de la page
html = response.text
# Création d'un objet BeautifulSoup pour analyser le HTML
soup = BeautifulSoup(html, "html.parser")

# Chaque citation est contenue dans une balise <div class="quote">
quotes = soup.find_all("div", class_="quote")

# Liste vide qui va contenir les données finales
results = []

# Boucle sur chaque citation trouvée sur la page
for quote in quotes:
    # Récupération du texte de la citation
    text = quote.find("span", class_="text").text
    # Récupération de l'auteur
    author = quote.find("small", class_="author").text
    # Récupération des tags (il peut y en avoir plusieurs)
    tags = [tag.text for tag in quote.find_all("a", class_="tag")]

    # Ajout des informations dans la liste results
    results.append({
        "citation": text,
        "auteur": author,
        "tags": ", ".join(tags)
    })

# Affichage de tous les résultats
for r in results:
    print(r)  