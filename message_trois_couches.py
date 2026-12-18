"""CryptoBox - brique 1 : challenge du message a trois couches (binome 52).
Ordre de chiffrement : 1) transposition (DOIGT)  2) Cesar (k inconnu)  3) substitution.
On retire donc : substitution, puis Cesar (force brute), puis transposition."""
import cesar
import substitution
import transposition

MESSAGE = "DCFZABRSEZ"
CLE_SUBSTITUTION = "BNVGKZHUCIEYRQLMFTPAOSJDXW"
MOT_CLE = "DOIGT"

apres_couche_3 = substitution.dechiffrer(MESSAGE, CLE_SUBSTITUTION)
print("Apres la couche 3 (substitution) :", apres_couche_3)
print()
print("Force brute sur Cesar, puis retrait de la transposition :")
for k, texte in cesar.force_brute(apres_couche_3):
    print(f"k = {k:2d} : {texte} -> {transposition.dechiffrer(texte, MOT_CLE)}")
print()
print("A toi de reperer la seule ligne lisible : les 8 premieres lettres sont le flag.")
