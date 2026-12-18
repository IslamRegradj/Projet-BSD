"""CryptoBox - brique 1 : substitution monoalphabetique.
La cle est un alphabet de 26 lettres : A -> 1re lettre de la cle, B -> 2e, etc."""
import sys

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def verifier_cle(cle):
    if len(cle) != 26 or sorted(cle) != list(ALPHABET):
        raise ValueError("La cle doit contenir les 26 lettres, chacune une seule fois.")


def chiffrer(message, cle):
    verifier_cle(cle)
    return "".join(cle[ALPHABET.index(c)] for c in message)


def dechiffrer(chiffre, cle):
    verifier_cle(cle)
    return "".join(ALPHABET[cle.index(c)] for c in chiffre)   # position dans la cle


if __name__ == "__main__":
    # python substitution.py chiffrer CLE MESSAGE | dechiffrer CLE CHIFFRE
    if len(sys.argv) == 4 and sys.argv[1] in ("chiffrer", "dechiffrer"):
        f = chiffrer if sys.argv[1] == "chiffrer" else dechiffrer
        print(f(sys.argv[3].upper(), sys.argv[2].upper()))
    else:
        cle = "QWERTYUIOPASDFGHJKLZXCVBNM"
        ok = chiffrer("ATTAQUE", cle) == "QZZQJXT" and dechiffrer("QZZQJXT", cle) == "ATTAQUE"
        print("[OK]" if ok else "[ECHEC]", "Substitution : ATTAQUE -> QZZQJXT")
