# scraping_quotes_multipages.py
# Bibliothèque pour envoyer des requêtes HTTP (aller chercher une page web)
import requests
# Bibliothèque pour analyser et parcourir le HTML
from bs4 import BeautifulSoup
# Bibliothèque pour écrire dans un fichier CSV
import csv                                                    

# URL du site
base_url = "https://quotes.toscrape.com"                      
url = "https://quotes.toscrape.com"                           

# Liste vide qui va contenir les données finales
results = []

# Boucle : tant que url contient une adresse, on continue
while url:                                                    
    print(f"Lecture de : {url}")                              

    # Envoi d'une requête HTTP pour récupérer le contenu de la page
    response = requests.get(url)
    response.encoding = "utf-8"
    # Contenu HTML brut de la page
    html = response.text
    # Création d'un objet BeautifulSoup pour analyser le HTML
    soup = BeautifulSoup(html, "html.parser")

    # Chaque citation est contenue dans une balise <div class="quote">
    quotes = soup.find_all("div", class_="quote")

    for quote in quotes:
        text = quote.find("span", class_="text").text
        author = quote.find("small", class_="author").text
        tags = [tag.text for tag in quote.find_all("a", class_="tag")]

        results.append({
            "citation": text,
            "auteur": author,
            "tags": ", ".join(tags)
        })

    # Recherche du bouton "Next" en bas de la page             
    next_button = soup.find("li", class_="next")              
    if next_button:                                           
        # Le lien est du type "/page/2/" -> on le colle derrière base_url
        url = base_url + next_button.a["href"]                
    else:                                                     
        # Plus de bouton "Next" = dernière page -> fin de la boucle
        url = None                                            

# Enregistrement de tous les résultats dans un fichier CSV    
with open("citations.csv", "w", newline="", encoding="utf-8-sig") as fichier:
    writer = csv.DictWriter(fichier, fieldnames=["citation", "auteur", "tags"])
    writer.writeheader()
    writer.writerows(results)

print(f"{len(results)} citations enregistrées dans citations.csv")   