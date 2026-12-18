# CryptoBox (BSD, USTHB), équipe 52

Outil construit brique par brique dans la matière **Bio & Sécurisation des Données**.
Tout est codé à la main en Python 3, **sans bibliothèque de cryptographie** (seulement `sys` et `unicodedata`).

## Contenu du dépôt

| Brique | Fichier | Rôle |
|---|---|---|
| 1 | `cesar.py` | César : chiffrer, déchiffrer, force brute (25 clés) |
| 1 | `substitution.py` | Substitution avec une clé de 26 lettres |
| 1 | `transposition.py` | Transposition par colonnes avec mot-clé |
| 1 | `message_trois_couches.py` | Challenge : retirer les trois couches du message de l'équipe |
| 2 | `vigenere.py` | Vigenère : chiffrer et déchiffrer |
| 2 | `casseur_vigenere.py` | Casseur de Vigenère par fréquences, et bonus à longueur inconnue |
| 2 | `textes/` | Textes chiffrés du TP2 |

## Lancer l'outil

Python 3 suffit, rien à installer. Sans argument, chaque module lance ses tests.

```bash
python cesar.py                          # test : BONJOUR k=3 donne ERQMRXU
python cesar.py chiffrer 3 BONJOUR
python cesar.py dechiffrer 3 ERQMRXU
python cesar.py brute ERQMRXU            # force brute : les 25 clés

python substitution.py chiffrer QWERTYUIOPASDFGHJKLZXCVBNM ATTAQUE
python substitution.py dechiffrer QWERTYUIOPASDFGHJKLZXCVBNM QZZQJXT

python transposition.py chiffrer PORTE RENDEZVOUSAMIDI
python transposition.py dechiffrer PORTE ESIEVMRZANOIDUD

python message_trois_couches.py          # challenge du TP1

python vigenere.py test
python vigenere.py chiffrer CLE "ATTAQUE A L'AUBE"
python casseur_vigenere.py textes/casseur.txt 6
python casseur_vigenere.py textes/bonus.txt
```

Convention de la brique 1 : lettres majuscules A à Z, sans espaces ni accents.

## Brique 1 : les trois chiffrements classiques

**César.** On décale chaque lettre de k places : `C = (M + k) mod 26` (A = 0 … Z = 25).
Pour déchiffrer, on décale de −k. Il n'y a que 25 clés, donc `force_brute` les teste toutes et on lit la ligne qui a du sens.

**Substitution.** La clé est un alphabet mélangé : A devient la 1re lettre de la clé, B la 2e, etc.
`verifier_cle` refuse une clé qui n'a pas 26 lettres distinctes. Pour déchiffrer, on cherche la **position** de la lettre chiffrée dans la clé (`cle.index`) : cette position donne la lettre claire.

**Transposition par colonnes.** On écrit le message en lignes sous le mot-clé (dernière ligne complétée par des `X`),
on numérote les colonnes dans l'ordre alphabétique des lettres du mot-clé (à lettres égales, la colonne de gauche d'abord),
puis on lit chaque colonne de haut en bas. Pour déchiffrer, on redécoupe le chiffré en colonnes de même hauteur, on les replace à leur position d'origine et on lit ligne par ligne.

**Le message à trois couches.** Le message est chiffré dans l'ordre transposition, César, substitution.
On retire donc les couches dans l'ordre inverse : substitution, puis César (clé inconnue, on teste les 25 clés), puis transposition.
Une seule des 25 lignes produit un mot lisible, et ses 8 premières lettres forment le flag.

## Brique 2 : Vigenère et son casseur

**Vigenère.** Chaque lettre est décalée par la lettre de clé correspondante, la clé étant répétée : `C = (M + K) mod 26`, `M = (C − K) mod 26`.
La clé n'avance que sur les lettres (espaces, chiffres et ponctuation sont recopiés), les accents sont retirés et tout passe en majuscules.

**Casseur.** Si la clé a L lettres, les lettres 1, 1+L, 1+2L… sont décalées par la même lettre de clé : chaque colonne est un César.
Dans chaque colonne, la lettre la plus fréquente est un E chiffré (français), ce qui donne le décalage et donc la lettre de clé.
On vérifie en déchiffrant avec `vigenere.py` : le texte doit être lisible.
Si la longueur est inconnue, on essaie L = 2 à 10, on compte les petits mots français (LE, LA, DE, ET…) et on retient la plus petite longueur lisible.

## Captures d'écran

<!-- Ajouter ici les captures : tests de chaque module, force brute, casseur.
     Mettre les images dans un dossier captures/ puis : ![test](captures/test.png) -->

## Limites

- La brique 1 travaille uniquement sur des lettres A-Z sans espaces (convention du sujet).
- La transposition ajoute des `X` de bourrage : au déchiffrement, ils restent à la fin du texte.
- Le casseur suppose un texte français assez long (environ 450 mots).
