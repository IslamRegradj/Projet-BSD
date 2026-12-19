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
| 3 | `rsa_jouet.py` | RSA jouet codé à la main : clés, chiffrer, déchiffrer, casser un petit RSA |
| 3 | `empreintes.py` | Empreintes SHA-256 d'un texte ou d'un fichier, comparaison, recherche d'un mot de passe |
| 3 | `tp3_challenge.py` | Les trois questions du challenge du TP3 |
| 4 | `tp4_enquete.py` | Enquête « L'interro a fuité » : score de la trace contre chaque suspect, puis déchiffrement |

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

python rsa_jouet.py                      # tests du sujet (n=55, d=27, BSD -> 1 2 27...)
python rsa_jouet.py cles 5 11 3          # fabriquer les clés
python rsa_jouet.py chiffrer BSD 3 55    # chiffrer un mot lettre par lettre
python rsa_jouet.py dechiffrer 27 55 1 2 27
python rsa_jouet.py casser 55 3          # factoriser n et retrouver d

python empreintes.py                     # tests SHA-256 du sujet
python empreintes.py texte "abc"
python empreintes.py fichier cesar.py
python empreintes.py comparer a.txt b.txt
python empreintes.py mdp EMPREINTE       # bonus : retrouver un mot de passe de 4 lettres
python tp3_challenge.py                  # challenge du TP3

pip install opencv-python                # une seule fois
python tp4_enquete.py                    # enquête du TP4 (trace.png + dossier suspects/)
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

## Brique 3 : RSA jouet et empreintes SHA-256

**RSA jouet** (`rsa_jouet.py`, sans bibliothèque RSA ni `pow(m, e, n)`).
- Clés : `n = p × q` et `φ = (p − 1) × (q − 1)`. On vérifie que `e` n'a aucun diviseur commun avec `φ` (aucun nombre de 2 à e ne divise à la fois e et φ), puis on cherche `d` en essayant d = 1, 2, 3… jusqu'à `(e × d) mod φ = 1`.
- `puissance_mod(m, e, n)` : on part de `r = 1` et on répète e fois `r = (r × m) mod n`. Les nombres restent toujours plus petits que n.
- Chiffrer : `c = mᵉ mod n`. Déchiffrer : `m = cᵈ mod n`. Pour un mot (A = 0 … Z = 25), chaque lettre est chiffrée seule, donc un mot de 8 lettres donne 8 nombres. Il faut `n > 25`.
- Casser un petit RSA : on trouve `p` en testant les diviseurs 2, 3, 4… de `n`, on en déduit `q`, `φ` puis `d`, et on déchiffre. Cela marche parce que `n` est petit ; un vrai `n` de 2048 bits ne peut pas être factorisé ainsi.

**SHA-256** (`empreintes.py`, avec la bibliothèque standard `hashlib`).
- Empreinte d'un texte, et d'un fichier lu par morceaux de 64 Ko. Comparer deux fichiers revient à comparer leurs deux empreintes : identiques ou modifiés.
- Bonus : l'empreinte ne se « déchiffre » pas, mais un mot de passe de 4 lettres majuscules n'offre que 26⁴ = 456 976 possibilités. On les essaie toutes (AAAA, AAAB… ZZZZ), on hache chaque essai et on garde celui qui a la même empreinte.

## Brique 4 : l'enquête « L'interro a fuité »

**Méthode** (`tp4_enquete.py`). La trace relevée sur la clé USB est comparée à l'empreinte complète de chaque suspect avec le score du sujet :
1. la trace est réduite de moitié, puis **tournée** de −60° à +60° (par pas de 3°), car elle est penchée ;
2. à chaque angle, on la **fait glisser** sur l'empreinte (`matchTemplate`) et on mesure la ressemblance de 0 à 1 ;
3. on garde le **meilleur** score. On compare seulement le **centre** de la trace, car le fond gris de la clé USB fausserait le résultat.

**Décision.** Seuil = **0,60**. Si le meilleur score dépasse 0,60, ce suspect est le coupable : sa clé est la clé de Vigenère qui déchiffre le message (`vigenere.py`), et la phrase se termine par « LE CODE EST … ».
Si aucun score ne dépasse 0,60, personne n'a ce doigt et la réponse est `INCONNU`.

### Tableau de tous les scores

| Suspect | Clé | Score |
|---|---|---|
| **Team 42** | **SEQUOIA** | **0,80** |
| Team 38 | ERABLE | 0,38 |
| Team 49 | PIMENT | 0,35 |
| Team inconnue | POIVRIER | 0,33 |
| Team inconnue | JASMIN | 0,33 |
| Team 11 | FIGUIER | 0,31 |
| Team 24 | NOYER | 0,30 |
| Team 21 | AMANDE | 0,28 |
| Team 41 | CYPRES | 0,28 |
| Team 23 | CERISIER | 0,28 |
| Team inconnue | MIMOSA | 0,27 |
| Team 7 | NOISETTE | 0,27 |
| Team 26 | MYRTILLE | 0,27 |
| Team 2 | SAFRAN | 0,27 |
| Team 19 | ORANGER | 0,27 |
| Team 27 | COTON | 0,26 |
| Team 14 | VANILLE | 0,25 |
| Team 9 | CANNELLE | 0,25 |
| Team 4 | OLIVIER | 0,25 |
| Team 50 | CORIANDRE | 0,24 |
| Team 13 | GINGEMBRE | 0,24 |
| Team 52 (nous) | ANIS | 0,24 |
| Team 45 | MELEZE | 0,24 |
| Team 15 | MUSCADE | 0,24 |
| Team 18 | BASILIC | 0,23 |
| Team 3 | TAMARIN | 0,22 |
| Team 40 | PEUPLIER | 0,22 |
| Team 17 | ROMARIN | 0,22 |
| Team 35 | ORCHIDEE | 0,21 |
| Team 29 | LILAS | 0,19 |

Seuil utilisé : 0,60. Seul Team 42 le dépasse.


## resultats

- Meilleur score : 0,80
- Coupable : Team 42 (clé SEQUOIA)
- Message déchiffré : FELICITATIONS, DETECTIVE ! VOTRE PRIX : UN CONSEIL GRATUIT, REVISEZ LE COURS. LE CODE EST CITROUILLE.
- Code saisi : CITROUILLE


### Le piège rencontré

Le piège que j'ai rencontré est le **faux doigt apparent**. Avec seulement les 5 empreintes de mon carnet, tous les scores étaient entre 0,24 et 0,38, sous le seuil de 0,60 : le programme répondait INCONNU. Mais le sujet précise que le coupable n'est jamais dans son propre carnet, donc ce résultat n'était pas fiable. J'ai récupéré les empreintes des autres teams sur Discord et je les ai ajoutées au dossier `suspects/` (30 suspects au total). Un seul score a dépassé le seuil : Team 42 (clé SEQUOIA) avec 0,80. Le suivant, Team 38 (ERABLE), n'a que 0,38 : les empreintes qui ressemblent à la trace restent très en dessous de celle du vrai coupable. Le déchiffrement avec la clé SEQUOIA donne une phrase lisible, ce qui confirme le résultat.

### Empreinte annotée (bonus)

La trace a été prise dans la zone encadrée en rouge de l'empreinte de Team 42 (clé SEQUOIA), avec une rotation de −18° et un score de 0,80.

![empreinte annotée](annotee.png)


## Captures d'écran


### Brique 1 : César, substitution, transposition
![Tests brique 1](captures/brique1_tests.png)
![César](captures/cesar_test.png)
![Message à trois couches](captures/trois_couches.png)

### Brique 2 : casseur de Vigenère
![Casseur Vigenère](captures/casseur_vigenere.png)

### Brique 3 : RSA jouet et SHA-256
![TP3](captures/tp3_challenge.png)

### Brique 4 : enquête
![Scores TP4](captures/tp4_scores.png)

## Limites

- Le RSA jouet n'est pas sûr : les nombres sont petits et il n'y a pas de bourrage, il sert uniquement à comprendre.
- La brique 1 travaille uniquement sur des lettres A-Z sans espaces (convention du sujet).
- La transposition ajoute des `X` de bourrage : au déchiffrement, ils restent à la fin du texte.
- Le casseur suppose un texte français assez long (environ 450 mots).
