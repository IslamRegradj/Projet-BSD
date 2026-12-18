"""CryptoBox - brique 2, partie B : casseur de Vigenere par analyse de frequences.

Principe : si la cle a L lettres, les lettres 1, 1+L, 1+2L... sont toutes
decalees par la meme lettre de cle, donc chaque colonne est un simple Cesar.
Dans un texte francais, la lettre la plus frequente est E : on en deduit le decalage.
"""
import sys
from vigenere import ALPHABET, dechiffrer, normaliser

MOTS_FRANCAIS = (" LE ", " LA ", " LES ", " DE ", " DES ", " ET ", " UN ",
                 " UNE ", " EST ", " EN ", " DU ", " QUI ", " QUE ")


def garder_lettres(texte):
    """Garde seulement les lettres (espaces, ponctuation, retours a la ligne ignores)."""
    return "".join(c for c in normaliser(texte) if c in ALPHABET)


def lettre_la_plus_frequente(colonne):
    comptes = {}
    for c in colonne:
        comptes[c] = comptes.get(c, 0) + 1
    return max(comptes, key=comptes.get)


def casser(texte, longueur):
    """Retrouve la cle d'un texte francais dont on connait la longueur de cle."""
    lettres = garder_lettres(texte)
    cle = ""
    for j in range(longueur):
        colonne = lettres[j::longueur]                    # lettres j, j+L, j+2L...
        frequente = lettre_la_plus_frequente(colonne)     # c'est un E chiffre
        decalage = (ALPHABET.index(frequente) - ALPHABET.index("E")) % 26
        cle += ALPHABET[decalage]                         # lettre de rang 'decalage'
    return cle


def score_lisibilite(texte_clair):
    """Nombre de petits mots francais courants : plus il est grand, plus c'est lisible."""
    return sum(texte_clair.count(mot) for mot in MOTS_FRANCAIS)


def casser_longueur_inconnue(texte, lmin=2, lmax=10):
    """Essaie L = lmin..lmax. Retourne (L, cle) pour la plus petite longueur lisible."""
    essais = []
    for longueur in range(lmin, lmax + 1):
        cle = casser(texte, longueur)
        essais.append((longueur, cle, score_lisibilite(dechiffrer(texte, cle))))
    meilleur = max(s for _, _, s in essais)
    for longueur, cle, s in essais:              # du plus petit L au plus grand
        if s >= 0.6 * meilleur:
            return longueur, cle, essais


if __name__ == "__main__":
    # Usage : python casseur_vigenere.py textes/casseur.txt 6      (longueur connue)
    #         python casseur_vigenere.py textes/bonus.txt          (longueur inconnue)
    with open(sys.argv[1], encoding="utf-8") as f:
        texte = f.read()
    if len(sys.argv) >= 3:
        cle = casser(texte, int(sys.argv[2]))
        print("Cle trouvee :", cle)
    else:
        longueur, cle, essais = casser_longueur_inconnue(texte)
        for l, k, s in essais:
            print(f"L = {l:2d}  cle {k:<10}  score {s}")
        print("Longueur retenue :", longueur, "| cle :", cle)
    print("--- debut du texte dechiffre ---")
    print(dechiffrer(texte, cle)[:250])
