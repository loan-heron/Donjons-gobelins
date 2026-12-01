# Le Donjon des Gobelins

Jeu de rôle textuel en Python, jouable dans un terminal.

**Équipe :** Evan Kalaycioglu, Loan et Lucas
**Établissement :** La Manu, campus de Chartres
**Matière :** Algorithmique / Pratique (ALGOPRA5)

## Lancer le jeu

Prérequis : Python 3.8 ou plus récent. Aucune bibliothèque externe n'est requise.

Depuis la racine du projet :

```bash
python3 src/main.py
```

Le menu permet de jouer, de choisir un héros, de consulter les règles ou de quitter.
Les héros disponibles sont Lucas (archer), Loan (magicien), Evan (chevalier) et
Lagertha (valkyrie). Chaque personnage a ses propres points de vie, potions et
plage de dégâts.

| Héros | PV | Potions | Attaque |
| --- | ---: | ---: | ---: |
| Lucas, archer | 140 | 3 | 10 à 20 |
| Loan, magicien | 130 | 4 | 10 à 20 |
| Evan, chevalier | 170 | 2 | 10 à 18 |
| Lagertha, valkyrie | 110 | 3 | 13 à 22 |

## Règles

Le héros doit vaincre trois monstres dans l'ordre : le Gobelin, l'Orc et le Boss.
Les points de vie et le stock de potions sont conservés entre les salles. À chaque
tour de combat, le joueur peut :

| Choix | Action | Effet |
| --- | --- | --- |
| 1 | Attaquer | Inflige des dégâts aléatoires selon le héros choisi. |
| 2 | Boire une potion | Rend 25 à 40 PV, sans dépasser les PV maximum, et consomme une potion. |
| 3 | Fuir | Réussite avec une chance sur deux ; un échec fait perdre 5 à 10 PV. |

Un monstre encore vivant riposte après l'action du héros. Une potion n'est pas
consommée si le stock est vide. Chaque monstre vaincu rapporte son XP :

| Salle | Monstre | PV | Dégâts | XP |
| --- | --- | ---: | ---: | ---: |
| 1 | Gobelin | 40 | 5 à 10 | 20 |
| 2 | Orc | 70 | 8 à 15 | 50 |
| 3 | Boss | 120 | 12 à 22 | 150 |

La partie se termine par une victoire après le Boss, une défaite lorsque les PV
tombent à zéro ou un abandon après une fuite réussie. Le bilan affiche les PV,
les potions restantes et le score d'XP.

## Organisation

Le jeu complet (héros, monstres, potions, menus et combats) est regroupé dans
`src/main.py`.
