"""CryptoBox - brique 3, partie A : RSA jouet code a la main.
Interdit par le sujet : bibliotheque RSA et pow(m, e, n). Tout est refait ici."""
import sys

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def pgcd(a, b):
    while b:
        a, b = b, a % b
    return a


def verifier_e(e, phi):
    """Aucun nombre de 2 a e ne doit diviser a la fois e et phi."""
    for k in range(2, e + 1):
        if e % k == 0 and phi % k == 0:
            return False
    return True


def trouver_d(e, phi):
    """Essaie d = 1, 2, 3... jusqu'a (e * d) mod phi = 1."""
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d
    raise ValueError("Pas d'inverse : e n'est pas valide pour ce phi.")


def fabriquer_cles(p, q, e):
    n = p * q
    phi = (p - 1) * (q - 1)
    if n <= 25:
        raise ValueError("Il faut n > 25 pour chiffrer des lettres.")
    if not verifier_e(e, phi):
        raise ValueError("e a un diviseur commun avec phi.")
    d = trouver_d(e, phi)
    return n, phi, d


def puissance_mod(m, e, n):
    """m^e mod n : r = 1, puis on repete e fois r = (r * m) mod n."""
    r = 1
    for _ in range(e):
        r = (r * m) % n
    return r


def chiffrer(m, e, n):
    return puissance_mod(m, e, n)


def dechiffrer(c, d, n):
    return puissance_mod(c, d, n)


def chiffrer_mot(mot, e, n):
    """Chaque lettre est chiffree seule (A = 0 ... Z = 25)."""
    return [chiffrer(ALPHABET.index(c), e, n) for c in mot.upper()]


def dechiffrer_mot(nombres, d, n):
    return "".join(ALPHABET[dechiffrer(c, d, n)] for c in nombres)


def casser(n, e):
    """Casse un petit RSA : on cherche p en essayant les diviseurs 2, 3, 4...
    Retourne (p, q, phi, d)."""
    p = next(i for i in range(2, n) if n % i == 0)
    q = n // p
    phi = (p - 1) * (q - 1)
    return p, q, phi, trouver_d(e, phi)


def tests():
    n, phi, d = fabriquer_cles(5, 11, 3)
    verifs = [
        ("p=5 q=11 e=3 -> n=55, phi=40, d=27", (n, phi, d) == (55, 40, 27)),
        ("chiffrer 9 -> 14 ; dechiffrer 14 -> 9", chiffrer(9, 3, 55) == 14 and dechiffrer(14, 27, 55) == 9),
        ("chiffrer BSD -> 1 2 27", chiffrer_mot("BSD", 3, 55) == [1, 2, 27]),
    ]
    n2, _, d2 = fabriquer_cles(61, 53, 17)
    verifs += [
        ("p=61 q=53 e=17 -> n=3233, d=2753", (n2, d2) == (3233, 2753)),
        ("chiffrer 65 -> 2790", chiffrer(65, 17, 3233) == 2790),
    ]
    for texte, ok in verifs:
        print("[OK]" if ok else "[ECHEC]", texte)


if __name__ == "__main__":
    # python rsa_jouet.py cles P Q E | chiffrer MOT E N | dechiffrer D N c1 c2 ... | casser N E
    a = sys.argv[1:]
    if not a:
        tests()
    elif a[0] == "cles":
        n, phi, d = fabriquer_cles(int(a[1]), int(a[2]), int(a[3]))
        print(f"n = {n}, phi = {phi}, d = {d}")
        print(f"cle publique (n={n}, e={a[3]}) ; cle privee (n={n}, d={d})")
    elif a[0] == "chiffrer":
        print(*chiffrer_mot(a[1], int(a[2]), int(a[3])))
    elif a[0] == "dechiffrer":
        print(dechiffrer_mot([int(x) for x in a[3:]], int(a[1]), int(a[2])))
    elif a[0] == "casser":
        p, q, phi, d = casser(int(a[1]), int(a[2]))
        print(f"p = {p}, q = {q}, phi = {phi}, d = {d}")
