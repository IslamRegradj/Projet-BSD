"""CryptoBox - brique 2, partie A : module Vigenere (sans bibliotheque).

Conventions imposees par le sujet :
  1. tout en majuscules, accents retires ;
  2. espaces, chiffres et ponctuation sont recopies tels quels ;
  3. la cle n'avance que sur les lettres.
"""
import sys
import unicodedata

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def normaliser(texte):
    """Majuscules + accents retires (e accent aigu -> E, etc.)."""
    sans_accents = unicodedata.normalize("NFD", texte)
    sans_accents = "".join(c for c in sans_accents if unicodedata.category(c) != "Mn")
    return sans_accents.upper()


def _vigenere(texte, cle, sens):
    """sens = +1 pour chiffrer (M + K), -1 pour dechiffrer (C - K)."""
    cle = "".join(c for c in normaliser(cle) if c in ALPHABET)
    if not cle:
        raise ValueError("La cle doit contenir au moins une lettre.")
    resultat = ""
    i = 0  # position dans la cle : n'avance que sur les lettres
    for c in normaliser(texte):
        if c in ALPHABET:
            decalage = ALPHABET.index(cle[i % len(cle)])      # A=0, B=1, ...
            nouveau = (ALPHABET.index(c) + sens * decalage) % 26
            resultat += ALPHABET[nouveau]
            i += 1
        else:
            resultat += c  # espace, chiffre, ponctuation : recopie
    return resultat


def chiffrer(message, cle):
    return _vigenere(message, cle, +1)


def dechiffrer(chiffre, cle):
    return _vigenere(chiffre, cle, -1)


def tests():
    """Vecteurs de test du sujet."""
    cas = [
        ("ATTAQUE A L'AUBE", "CLE", "CEXCBYG L P'CFFG"),
        ("LA CLE, 14H", "TP", "EP VAX, 14W"),
    ]
    for clair, cle, attendu in cas:
        obtenu = chiffrer(clair, cle)
        ok = obtenu == attendu and dechiffrer(obtenu, cle) == normaliser(clair)
        print(f"[{'OK' if ok else 'ECHEC'}] cle {cle} : {clair!r} -> {obtenu!r}")
    return True


if __name__ == "__main__":
    # Usage : python vigenere.py chiffrer CLE "message"
    #         python vigenere.py dechiffrer CLE "chiffre"
    #         python vigenere.py test
    if len(sys.argv) == 4 and sys.argv[1] in ("chiffrer", "dechiffrer"):
        action = chiffrer if sys.argv[1] == "chiffrer" else dechiffrer
        print(action(sys.argv[3], sys.argv[2]))
    else:
        tests()
