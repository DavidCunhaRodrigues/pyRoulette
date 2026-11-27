# PyRoulette

Un petit jeu en terminal, en Python, inspiré du jeu Buckshot Roulette, que j'ai fait juste après avoir découvert les classes en cours. Ça se joue dans le terminal : on affronte un adversaire qui joue au hasard, avec un canon rempli de balles réelles et de balles factices.

## Pourquoi je le poste

Je suis retombé sur ce code en refaisant le tour de mes anciens projets en terminal. Je l'ai relu et j'ai trouvé ça sympa de voir d'où je partais : ma façon de découper, de nommer, de gérer les tours et l'affichage n'a plus grand-chose à voir avec ce que je fais aujourd'hui. Ça m'a donné envie de le garder et de le montrer, justement pour voir mon évolution.

Je le mets sur GitHub tel qu'il est. C'est un premier projet de POO : il contient des bugs et tout ne marche pas toujours comme je l'avais voulu. Je préfère le dire clairement plutôt que de faire comme si tout était parfait.

Je compte le reprendre quand j'ai du temps libre, avec le regard que j'ai maintenant en MIAGE : corriger les bugs, mieux organiser le code et rendre le jeu plus agréable à jouer. Et pourquoi pas, plus tard, refaire la même chose avec cette version améliorée, pour améliorer mon amélioration et voir à nouveau ce qui aura changé dans ma manière de faire.

## L'idée de départ

Avant de coder, j'avais écrit une petite présentation du projet, et j'ai vu en la relisant que j'avais vu plus grand que ce que j'ai réellement fait. Je voulais :

- des niveaux avec une difficulté croissante, et des "boss" à affronter
- 3 points de vie pour chaque camp
- six bonus : la scie (dégâts doublés sur un tir), les jumelles (voir ce qu'il y a dans le canon), la boisson énergétique (récupérer de la vie), la doudoune bien épaisse (ne subir aucun dégât pendant une action), un biscuit chinois (un effet au hasard, bon ou mauvais) et un sablier (rejouer un tour précédent)
- une action "se défendre" en plus du tir et des bonus
- des bonus aussi pour l'ordinateur

Le découpage en classes (`Personnage`, `Canon`, `Bonus`, `Jeu`), je l'avais déjà en tête dès le début et je l'ai gardé. Par contre, j'ai vite vu que j'avais été trop ambitieux pour un premier projet de classes : au final j'ai codé quelque chose de plus simple, avec 3 manches à la place des niveaux et des boss, 3 bonus sur les 6, pas d'action de défense, et des bonus que seul le joueur peut utiliser.

Je ne les ai pas oubliées pour autant. Si je reprends le projet, ces idées de départ sont une bonne réserve de choses à ajouter.

## Ce que fait la version actuelle

La partie se joue en 3 manches. À chaque tour, on peut tirer sur l'adversaire (`t`) ou sur soi-même (`r`). Si on se tire dessus avec une balle factice, on rejoue. Avant de tirer, on reçoit un bonus au hasard qu'on peut utiliser tout de suite ou garder dans son inventaire (2 places maximum) :

- la doudoune absorbe un tir réel
- la loupe indique si la prochaine balle est réelle ou factice
- la boisson énergétique rend 1 point de vie

Le nombre de balles et de points de vie change à chaque manche, et la dernière est la plus dure : 1 seul point de vie.

## Lancer le jeu

Il faut juste Python 3, il n'y a aucune bibliothèque à installer.

```
python pyrouletteterminal.py
```

## Le code

Tout est en classes :

- `Personnage` gère les points de vie. `JoueurHumain` et `Adversaire` en héritent. Le joueur a un inventaire et répond avec `input()`, l'adversaire choisit au hasard.
- `Bonus` regroupe un nom et un effet.
- `Canon` contient les balles et s'occupe des tirs.
- `Jeu` lance les manches et fait alterner les tours.

## Ce qui ne va pas

En le relisant maintenant, je vois pas mal de choses à reprendre.

Côté bugs : la loupe utilise directement la variable globale `jeu` au lieu de recevoir le canon, le tirage de balle est un simple pile ou face qui ne tient pas compte des balles qu'il reste, et les bonus pris dans l'inventaire sont retirés mais jamais appliqués.

Côté jeu : l'affichage est chargé et peu lisible, et quand on tire, le tour de l'adversaire enchaîne directement sans pause, donc on est vite perdu. Il n'y a pas non plus de résumé entre les manches, et la partie ne s'arrête pas proprement quand il y a un gagnant.

Côté code : l'affichage (`print`, `input`) est mélangé avec la logique du jeu dans les mêmes classes, et l'inventaire est mal géré.

## Ce que j'aimerais améliorer

- ajouter des pauses entre les actions et les tours
- ne pas donner de bonus au premier tour
- arrêter la partie dès qu'il y a un gagnant et proposer de rejouer
- afficher un résumé à la fin de chaque manche, puis annoncer la suivante, en précisant que l'inventaire est vidé mais pas les points de vie
- simuler un vrai chargeur de balles mélangées
- refaire la gestion de l'inventaire
- séparer la logique du jeu de l'affichage et mieux découper le code
- ajouter les idées que j'avais prévues au départ : la scie, le biscuit chinois, le sablier, l'action de défense, des bonus pour l'ordinateur, et des niveaux avec des boss

Si j'ai le temps, j'aimerais aussi en faire une vraie version avec une interface graphique. Ce serait sympa de voir ce que ça donne.

David Cunha Rodrigues, L3 MIAGE à Orléans
