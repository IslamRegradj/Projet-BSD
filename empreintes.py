"""CryptoBox - brique 3, partie B : empreintes SHA-256 (bibliotheque standard hashlib)."""
import hashlib
import itertools
import sys

LETTRES = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def empreinte_texte(texte):
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def empreinte_fichier(chemin):
    """Lit le fichier par morceaux de 64 Ko pour supporter les gros fichiers."""
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for morceau in iter(lambda: f.read(65536), b""):
            h.update(morceau)
    return h.hexdigest()


def comparer_fichiers(chemin1, chemin2):
    """True si les deux fichiers sont identiques, False s'ils sont modifies."""
    return empreinte_fichier(chemin1) == empreinte_fichier(chemin2)


def retrouver_mot_de_passe(empreinte_cible, longueur=4):
    """Bonus : essaie AAAA, AAAB, ... ZZZZ et garde celui qui a la meme empreinte."""
    for lettres in itertools.product(LETTRES, repeat=longueur):
        essai = "".join(lettres)
        if empreinte_texte(essai) == empreinte_cible.lower():
            return essai
    return None


def tests():
    cas = [
        ("abc", "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"),
        ("", "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"),
        ("BSD", "49d9777da612e1f4e9269fa9f93ea324a66f9dcc7722ad812de124ef3f266d93"),
    ]
    for texte, attendu in cas:
        print("[OK]" if empreinte_texte(texte) == attendu else "[ECHEC]", repr(texte))


if __name__ == "__main__":
    # python empreintes.py texte "abc" | fichier f.txt | comparer a.txt b.txt | mdp EMPREINTE
    a = sys.argv[1:]
    if not a:
        tests()
    elif a[0] == "texte":
        print(empreinte_texte(a[1]))
    elif a[0] == "fichier":
        print(empreinte_fichier(a[1]))
    elif a[0] == "comparer":
        print("identiques" if comparer_fichiers(a[1], a[2]) else "modifies")
    elif a[0] == "mdp":
        print(retrouver_mot_de_passe(a[1]))
