"""CryptoBox - brique 1 : chiffre de Cesar (sans bibliotheque de cryptographie).
Convention : lettres majuscules A-Z uniquement, C = (M + k) mod 26."""
import sys

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def chiffrer(message, k):
    return "".join(ALPHABET[(ALPHABET.index(c) + k) % 26] for c in message)


def dechiffrer(chiffre, k):
    return chiffrer(chiffre, -k)          # decaler dans l'autre sens


def force_brute(chiffre):
    """Teste les 25 cles possibles et retourne la liste (k, texte)."""
    return [(k, dechiffrer(chiffre, k)) for k in range(1, 26)]


if __name__ == "__main__":
    # python cesar.py chiffrer 3 BONJOUR | dechiffrer 3 ERQMRXU | brute ERQMRXU
    if len(sys.argv) == 4 and sys.argv[1] in ("chiffrer", "dechiffrer"):
        f = chiffrer if sys.argv[1] == "chiffrer" else dechiffrer
        print(f(sys.argv[3].upper(), int(sys.argv[2])))
    elif len(sys.argv) == 3 and sys.argv[1] == "brute":
        for k, t in force_brute(sys.argv[2].upper()):
            print(f"k = {k:2d} : {t}")
    else:
        ok = chiffrer("BONJOUR", 3) == "ERQMRXU" and dechiffrer("ERQMRXU", 3) == "BONJOUR"
        print("[OK]" if ok else "[ECHEC]", "Cesar k=3 : BONJOUR -> ERQMRXU")
