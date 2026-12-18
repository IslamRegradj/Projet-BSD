"""CryptoBox - brique 4 : "L'interro a fuite" (equipe 52).

Organisation attendue des fichiers :
  trace.png                       la trace relevee sur la cle USB
  suspects/NOM_CLE.png            une empreinte complete par suspect, avec sa cle
                                  ex : suspects/Team41_CYPRES.png, suspects/Cedre_TAMARIN.png
  textes/message_tp4.txt          le message chiffre avec Vigenere

Usage : python tp4_enquete.py            (necessite : pip install opencv-python)
"""
import glob
import os

import cv2

import vigenere

SEUIL = 0.60


def score(trace, empreinte):
    """Score de ressemblance de 0 a 1 (programme fourni par le sujet).
    On tourne la trace de -60 a +60 degres, on la fait glisser sur l'empreinte
    (matchTemplate) et on garde le meilleur resultat."""
    t = cv2.resize(trace, None, fx=0.5, fy=0.5)
    e = cv2.resize(empreinte, None, fx=0.5, fy=0.5)
    h, w = t.shape
    meilleur = -1
    for angle in range(-60, 61, 3):
        M = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1)
        r = cv2.warpAffine(t, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
        centre = r[h // 4:3 * h // 4, w // 4:3 * w // 4]     # le fond gris fausserait le score
        res = cv2.matchTemplate(e, centre, cv2.TM_CCOEFF_NORMED)
        meilleur = max(meilleur, res.max())
    return meilleur


def main():
    trace = cv2.imread("trace.png", 0)                       # 0 = niveaux de gris
    if trace is None:
        raise SystemExit("trace.png introuvable : mets la trace dans ce dossier.")

    resultats = []
    for chemin in sorted(glob.glob("suspects/*.png")):
        nom, cle = os.path.splitext(os.path.basename(chemin))[0].rsplit("_", 1)
        empreinte = cv2.imread(chemin, 0)
        resultats.append((score(trace, empreinte), nom, cle.upper()))

    resultats.sort(reverse=True)
    print(f"{'Suspect':<20}{'Cle':<12}{'Score':>6}")
    for s, nom, cle in resultats:
        print(f"{nom:<20}{cle:<12}{s:6.2f}")

    print()
    if resultats and resultats[0][0] >= SEUIL:
        s, nom, cle = resultats[0]
        print(f"Coupable : {nom} (score {s:.2f} >= {SEUIL}), cle {cle}")
        with open("textes/message_tp4.txt", encoding="utf-8") as f:
            print(vigenere.dechiffrer(f.read(), cle))
    else:
        print(f"Aucun score >= {SEUIL} : personne n'a ce doigt. Reponse : INCONNU")


if __name__ == "__main__":
    main()
