"""TP3 : les trois questions du challenge (equipe 52), resolues avec rsa_jouet et empreintes."""
import empreintes
import rsa_jouet

# Flag RSA : cle privee (n, d) et message chiffre donnes.
n, d = 26441, 14759
message = [1268, 19550, 16582, 7111, 458, 20357, 6811, 13626]
print("Flag RSA :", rsa_jouet.dechiffrer_mot(message, d, n))

# Flag casse RSA : cle publique seulement, on factorise n par divisions successives.
n2, e2 = 15721, 17
message2 = [5304, 13553, 7547, 13553, 1240, 10964, 14849, 26]
p, q, phi, d2 = rsa_jouet.casser(n2, e2)
print(f"Casse RSA : p = {p}, q = {q}, phi = {phi}, d = {d2}")
print("Flag casse RSA :", rsa_jouet.dechiffrer_mot(message2, d2, n2))

# Bonus : mot de passe de 4 lettres majuscules a partir de son empreinte SHA-256.
cible = "e165083d598536f792edb48f7352474914639b34b0f400f444a311ea73834890"
print("Mot de passe :", empreintes.retrouver_mot_de_passe(cible))
