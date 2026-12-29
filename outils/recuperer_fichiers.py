"""Télécharge les fichiers listés dans outils/fichiers-a-recuperer.txt et les ajoute au site.

- Une affiche (image) dont le chemin de destination se termine par .pdf est convertie en PDF au format A4.
  Plusieurs images séparées par « | » donnent un PDF de plusieurs pages.
- Une photo peut être réduite à une largeur maximale (troisième colonne)
  et rognée en bas d'un pourcentage de sa hauteur (quatrième colonne, facultative)
  ou à gauche d'un pourcentage de sa largeur (cinquième colonne, facultative) ;
  la sixième colonne (facultative) règle la qualité JPEG, de 1 à 95 (82 par défaut) ;
  la septième (facultative) rogne la photo à droite d'un pourcentage de sa largeur.
- Un fichier déjà présent n'est jamais retéléchargé.

Lancé automatiquement par GitHub (.github/workflows/recuperer-fichiers.yml).
"""
import io
import os
import sys
import urllib.request

import img2pdf
from PIL import Image, ImageOps

LISTE = "outils/fichiers-a-recuperer.txt"
AGENT = "SiteCommuneSaintHippolyte/1.0 (https://github.com/victorleblondd/saint-hippolyte)"
A4 = (img2pdf.mm_to_pt(210), img2pdf.mm_to_pt(297))


def telecharger(url):
    requete = urllib.request.Request(url, headers={"User-Agent": AGENT})
    with urllib.request.urlopen(requete, timeout=60) as reponse:
        return reponse.read()


def en_jpeg(donnees, largeur_max=None, rognage_bas=0, rognage_gauche=0, qualite=82, rognage_droite=0):
    image = ImageOps.exif_transpose(Image.open(io.BytesIO(donnees))).convert("RGB")
    if rognage_bas:
        hauteur = image.height - round(image.height * rognage_bas / 100)
        image = image.crop((0, 0, image.width, hauteur))
    if rognage_gauche or rognage_droite:
        gauche = round(image.width * rognage_gauche / 100)
        droite = image.width - round(image.width * rognage_droite / 100)
        image = image.crop((gauche, 0, droite, image.height))
    if largeur_max and image.width > largeur_max:
        hauteur = round(image.height * largeur_max / image.width)
        image = image.resize((largeur_max, hauteur), Image.LANCZOS)
    sortie = io.BytesIO()
    image.save(sortie, "JPEG", quality=qualite, optimize=True, progressive=True)
    return sortie.getvalue()


def en_pdf(liste):
    if len(liste) == 1 and liste[0][:4] == b"%PDF":
        return liste[0]
    images = [d if d[:3] == b"\xff\xd8\xff" else en_jpeg(d) for d in liste]  # PNG, WebP… : converties en JPEG
    mise_en_page = img2pdf.get_layout_fun(A4, fit=img2pdf.FitMode.into)
    return img2pdf.convert(images, layout_fun=mise_en_page)


def recuperer(source, destination, largeur, rognage_bas, rognage_gauche, qualite, rognage_droite):
    adresses = source.split("|")
    if destination.lower().endswith(".pdf"):
        donnees = en_pdf([telecharger(adresse) for adresse in adresses])
    else:
        donnees = telecharger(adresses[0])
        if destination.lower().endswith((".jpg", ".jpeg")):
            donnees = en_jpeg(donnees, largeur, rognage_bas, rognage_gauche, qualite, rognage_droite)
    os.makedirs(os.path.dirname(destination) or ".", exist_ok=True)
    with open(destination, "wb") as fichier:
        fichier.write(donnees)
    print(f"Ajouté : {destination} ({len(donnees) // 1024} Ko)")


def main():
    ajoutes, echecs = 0, 0
    with open(LISTE, encoding="utf-8") as liste:
        for ligne in liste:
            ligne = ligne.strip()
            if not ligne or ligne.startswith("#"):
                continue
            morceaux = ligne.split()
            source, destination = morceaux[0], morceaux[1]
            largeur = int(morceaux[2]) if len(morceaux) > 2 else None
            rognage_bas = float(morceaux[3]) if len(morceaux) > 3 else 0
            rognage_gauche = float(morceaux[4]) if len(morceaux) > 4 else 0
            qualite = int(morceaux[5]) if len(morceaux) > 5 else 82
            rognage_droite = float(morceaux[6]) if len(morceaux) > 6 else 0
            if os.path.exists(destination):
                print(f"Déjà présent : {destination}")
                continue
            try:
                recuperer(source, destination, largeur, rognage_bas, rognage_gauche, qualite, rognage_droite)
                ajoutes += 1
            except Exception as erreur:  # un fichier en échec ne bloque pas les autres
                print(f"::warning::Échec pour {destination} : {erreur}")
                echecs += 1
    with open(os.environ.get("GITHUB_OUTPUT", os.devnull), "a", encoding="utf-8") as sortie:
        sortie.write(f"ajoutes={ajoutes}\nechecs={echecs}\n")
    print(f"{ajoutes} fichier(s) ajouté(s), {echecs} échec(s).")


if __name__ == "__main__":
    sys.exit(main())
