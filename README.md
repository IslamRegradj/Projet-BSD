# CryptoBox : TP2, Vigenère et casseur (BSD, USTHB)

Projet de la matière **Bio & Sécurisation des Données** (équipe 52).
Cette brique ajoute à CryptoBox le chiffrement de Vigenère (partie A) et un casseur automatique (partie B).
Tout est codé à la main en Python 3, **sans bibliothèque de cryptographie** (seulement `sys` et `unicodedata`).

## Contenu du dépôt

| Fichier | Rôle |
|---|---|
| `vigenere.py` | chiffrer et déchiffrer avec Vigenère (partie A) |
| `casseur_vigenere.py` | retrouver la clé sans la connaître (partie B) et bonus à longueur inconnue |
| `textes/casseur.txt` | texte chiffré du sujet, clé de 6 lettres |
| `textes/bonus.txt` | texte chiffré du bonus, longueur de clé inconnue |

## Lancer l'outil

Python 3 suffit, rien à installer.

```bash
python vigenere.py test                              # les 2 vecteurs de test du sujet
python vigenere.py chiffrer CLE "ATTAQUE A L'AUBE"   # chiffrer
python vigenere.py dechiffrer CLE "CEXCBYG L P'CFFG" # déchiffrer

python casseur_vigenere.py textes/casseur.txt 6      # casseur, longueur de clé connue (6)
python casseur_vigenere.py textes/bonus.txt          # bonus, longueur inconnue (essai de 2 à 10)
```

## Partie A : comment fonctionne Vigenère

Chaque lettre est remplacée par la lettre décalée, mais le décalage change à chaque lettre : c'est la lettre de la clé, répétée.
On numérote l'alphabet A = 0, B = 1 … Z = 25.

- chiffrer : `C = (M + K) mod 26`
- déchiffrer : `M = (C − K) mod 26` (le `% 26` de Python gère le cas négatif)

Le code suit les trois conventions du sujet :
1. `normaliser()` passe tout en majuscules et retire les accents (décomposition Unicode puis suppression des accents).
2. Espaces, chiffres et ponctuation sont recopiés tels quels.
3. L'indice `i` de la clé n'est incrémenté **que lorsqu'on traite une lettre**, donc la clé « saute » les espaces, virgules et chiffres.

Tests du sujet (tous deux réussis) :
- clé `CLE` : `ATTAQUE A L'AUBE` donne `CEXCBYG L P'CFFG`
- clé `TP` : `LA CLE, 14H` donne `EP VAX, 14W`

## Partie B : comment fonctionne le casseur

Si la clé a L lettres, les lettres numéro 1, 1+L, 1+2L… sont toutes décalées par **la même lettre de clé** :
chaque colonne est donc un simple chiffre de César. Pour chaque colonne :

1. on garde seulement les lettres du texte (`garder_lettres`) ;
2. on découpe en L colonnes avec `lettres[j::L]` ;
3. on cherche la lettre la plus fréquente : en français c'est un **E**, donc c'est un E chiffré ;
4. décalage = (lettre trouvée − E) mod 26 ; la lettre de clé est la lettre de rang ce décalage ;
5. on assemble les L lettres pour obtenir la clé, puis on **vérifie** en déchiffrant avec la partie A : le texte doit être lisible.

La méthode marche sur n'importe quel texte français assez long (environ 450 mots), car chaque colonne est alors assez grande pour que le E domine.

### Bonus : longueur de clé inconnue

On essaie L = 2 à 10. Pour chaque L on casse la clé, on déchiffre, puis on compte les petits mots français
(LE, LA, LES, DE, DES, ET, UN, UNE, EST…). Un mauvais L donne du charabia (score très bas) ;
on retient **la plus petite longueur** dont le score est proche du meilleur. Pour le texte du bonus, un seul L sort nettement du lot.

## Captures d'écran

<!-- Ajouter ici : capture de `python vigenere.py test` et du résultat des deux casseurs.
     Mettre les images dans un dossier captures/ puis : ![test](captures/test.png) -->

## Limites

- Le casseur suppose un texte **français assez long** : sur un texte court, la lettre la plus fréquente d'une colonne peut ne pas être le E.
- Pour le bonus, on teste seulement L de 2 à 10, comme demandé.
