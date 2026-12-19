"""Annote l'empreinte du coupable : encadre la zone ou la trace a ete prise.

Usage (depuis le dossier Projet-BSD) :
    python annoter.py trace.png suspects/suspects-Team42_SEQUOIA.png annotee.png
"""
import sys

import cv2


def localiser(trace, empreinte):
    """Meme methode que le score du sujet, mais on garde aussi la position et l'angle."""
    t = cv2.resize(trace, None, fx=0.5, fy=0.5)
    e = cv2.resize(empreinte, None, fx=0.5, fy=0.5)
    h, w = t.shape
    meilleur, pos, angle_ok, taille = -1, None, 0, None
    for angle in range(-60, 61, 3):
        M = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1)
        r = cv2.warpAffine(t, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
        centre = r[h // 4:3 * h // 4, w // 4:3 * w // 4]
        res = cv2.matchTemplate(e, centre, cv2.TM_CCOEFF_NORMED)
        _, val, _, loc = cv2.minMaxLoc(res)
        if val > meilleur:
            meilleur, pos, angle_ok = val, loc, angle
            taille = (centre.shape[1], centre.shape[0])
    return meilleur, pos, angle_ok, taille


def main():
    if len(sys.argv) != 4:
        print(__doc__)
        return
    trace = cv2.imread(sys.argv[1], 0)
    empreinte = cv2.imread(sys.argv[2], 0)
    score, (x, y), angle, (cw, ch) = localiser(trace, empreinte)
    # on revient a l'echelle de l'image d'origine (les images ont ete reduites de moitie)
    x0, y0, x1, y1 = 2 * x, 2 * y, 2 * (x + cw), 2 * (y + ch)
    sortie = cv2.cvtColor(empreinte, cv2.COLOR_GRAY2BGR)
    cv2.rectangle(sortie, (x0, y0), (x1, y1), (0, 0, 255), 4)
    cv2.putText(sortie, f"trace : score {score:.2f}, rotation {angle} deg",
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
    cv2.imwrite(sys.argv[3], sortie)
    print(f"score {score:.2f} ; zone ({x0},{y0})-({x1},{y1}) ; rotation {angle} deg -> {sys.argv[3]}")


if __name__ == "__main__":
    main()
