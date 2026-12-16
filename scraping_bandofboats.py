"""Scraping des annonces Beneteau sur bandofboats.com (pages chargées en JavaScript)."""
import asyncio
import re

import pandas as pd

URLS = [
    "https://bandofboats.com/fr/buy/categorie/bateau-a-moteur/marque/beneteau",
    "https://www.bandofboats.com/fr/bateaux-a-vendre/vedettes-occasion-beneteau",
]
MAX_PAGES = 100
ANNEE = re.compile(r"^((?:19|20)\d{2})(?:\s+(Occasion|Neuf))?$", re.I)
PRIX = re.compile(r"^(\d[\d\s.]*)€\s*(HT|TTC)?")


def champ(motif, texte):
    m = re.search(motif, texte, re.I)
    return m.group(1).strip() if m else None


def extraire(texte, url):
    lignes = [l.strip() for l in texte.split("\n") if l.strip()]
    annonces = []
    for i in range(1, len(lignes)):
        annee, titre = ANNEE.match(lignes[i]), lignes[i - 1]
        if not annee or not titre.upper().startswith("BENETEAU"):
            continue
        bloc, prix = [], None
        for ligne in lignes[i + 1 : i + 15]:
            prix = PRIX.match(ligne)
            if prix or ANNEE.match(ligne):
                break
            bloc.append(ligne)
        etat = annee.group(2) or next((l for l in bloc if l in ("Occasion", "Neuf")), None)
        lieu = next((l for l in bloc if ":" not in l and l not in ("Occasion", "Neuf", "Pro")), None)
        t = " ".join(bloc)
        annonces.append({
            "marque": "Beneteau",
            "modele": titre[len("BENETEAU"):].strip(),
            "annee": int(annee.group(1)),
            "etat": etat,
            "localisation": lieu,
            "longueur_m": champ(r"Longueur hors tout\s*:\s*([\d.,]+)", t),
            "largeur_m": champ(r"Largeur\s*:\s*([\d.,]+)", t),
            "puissance_cv": champ(r"Puissance\s*:\s*(\d+)", t),
            "type_moteur": champ(r"Type de Moteur\s*:\s*(\w+)", t),
            "cabines": champ(r"cabines[^:]*:\s*(\d+)", t),
            "couchettes": champ(r"couchettes\s*:\s*(\d+)", t),
            "prix_eur": re.sub(r"\D", "", prix.group(1)) if prix else None,
            "taxe": prix.group(2) if prix else None,
            "source": url,
        })
    return annonces


async def main():
    from playwright.async_api import async_playwright

    toutes, vues = [], set()
    async with async_playwright() as p:
        navigateur = await p.chromium.launch()
        page = await navigateur.new_page(locale="fr-FR")
        for url in URLS:
            for n in range(1, MAX_PAGES + 1):
                try:
                    await page.goto(f"{url}?page={n}", timeout=60000)
                    await page.wait_for_timeout(4000)  # chargement + pause polie
                    texte = await page.inner_text("body")
                except Exception as e:
                    print("Erreur :", e)
                    break
                nouvelles = []
                for a in extraire(texte, url):
                    cle = tuple(v for k, v in a.items() if k != "source")
                    if cle not in vues:
                        vues.add(cle)
                        nouvelles.append(a)
                print(f"{url} page {n} : {len(nouvelles)} annonces")
                if not nouvelles:
                    if n == 1 and not toutes:
                        with open("debug_page.txt", "w", encoding="utf-8") as f:
                            f.write(texte)
                    break
                toutes += nouvelles
        await navigateur.close()

    pd.DataFrame(toutes).to_csv("bateaux_brut.csv", index=False, encoding="utf-8-sig")
    print(len(toutes), "annonces enregistrées dans bateaux_brut.csv")


if __name__ == "__main__":
    asyncio.run(main())
