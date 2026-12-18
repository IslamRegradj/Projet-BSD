"""CryptoBox - brique 1 : transposition par colonnes avec mot-cle.
Le message s'ecrit en lignes sous le mot-cle (derniere ligne completee par des X),
les colonnes sont numerotees dans l'ordre alphabetique des lettres du mot-cle,
puis lues de haut en bas dans cet ordre."""
import sys


def _ordre_colonnes(cle):
    # tri stable : a lettres egales, la colonne la plus a gauche passe d'abord
    return sorted(range(len(cle)), key=lambda i: (cle[i], i))


def chiffrer(message, cle):
    n = len(cle)
    while len(message) % n != 0:
        message += "X"                                   # bourrage
    lignes = [message[i:i + n] for i in range(0, len(message), n)]
    return "".join("".join(ligne[j] for ligne in lignes) for j in _ordre_colonnes(cle))


def dechiffrer(chiffre, cle):
    n = len(cle)
    hauteur = len(chiffre) // n
    colonnes = {}
    debut = 0
    for j in _ordre_colonnes(cle):                       # on redecoupe colonne par colonne
        colonnes[j] = chiffre[debut:debut + hauteur]
        debut += hauteur
    return "".join(colonnes[j][i] for i in range(hauteur) for j in range(n))


if __name__ == "__main__":
    # python transposition.py chiffrer MOTCLE MESSAGE | dechiffrer MOTCLE CHIFFRE
    if len(sys.argv) == 4 and sys.argv[1] in ("chiffrer", "dechiffrer"):
        f = chiffrer if sys.argv[1] == "chiffrer" else dechiffrer
        print(f(sys.argv[3].upper(), sys.argv[2].upper()))
    else:
        ok = (chiffrer("RENDEZVOUSAMIDI", "PORTE") == "ESIEVMRZANOIDUD"
              and dechiffrer("ESIEVMRZANOIDUD", "PORTE") == "RENDEZVOUSAMIDI")
        print("[OK]" if ok else "[ECHEC]", "Transposition PORTE : RENDEZVOUSAMIDI -> ESIEVMRZANOIDUD")
