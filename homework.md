Donné le 12 09

Créer un fichier de classe Inventory contenant une liste d'items, une longueur, des fonctions ( add, remove, select, get_selected_item ).

A la création d'un personnage, initialiser un nouvel inventaire.

-----------------------------

Créer une classe Potion, créer une instance 'potion de vie', l'ajouter a l'inventaire, ajouter l'arme de base dans l'inventaire.


-----

Créer une classe Item Qui va permettre aux potions et aux armes d'en hériter. Ajoutez une fonction dans la classe item qui permet de dessiner Et qui sera appelé par l'inventaire afin de dessiner à la fois les potions et les armes en fonction des emplacements qu'ils occupent.

Modifier dans l'affichage de l'inventaire La couleur de la case actuellement sélectionnée pour que le joueur soit au courant De quelles armes Ou qu'elle slot est actuellement activé.

----------------

Mousescrollup, Mousescrolldown qui va faire bouger la selection du personnage ( si potion selectionné, afficher le nombre ( comme actuellement ) sinon rien ), l'attaque va donc pouvoir se trigger uniquement si l'arme est selectionnée.

Afficher l'inventaire sous la forme de petits carrés gris avec les items dedans ( faire une fonction display dans la classe Inventory qui pourra êtr appelé par main_game )

-------

Nous faisons face à un nouveau problème dans notre classe Item, Ils ne trouvent pas L'image d'un objet.
Il faut impérativement tester si l'image existe pour pouvoir l'afficher , De plus actuellement le programme Affiche Ou cherche à afficher toutes les images de ton inventaire même si l'item n'existe pas à la position i

Il y a donc 2 actions à effectuer :
- Regardez si un item existe à la position I pour lancer le dessin
- Tester si l'item en question a bien une image À afficher, Et si c'est pas le cas on le dessine pas

Modifier dans l'affichage de l'inventaire La couleur de la case actuellement sélectionnée pour que le joueur soit au courant De quelles armes Ou qu'elle slot est actuellement activé.




ligne 428-429

Continuer à créer Les classes de drop jusqu'à l'affichage des drops sur l'écran.
Drop manager va appeler l'affichage des drop Qui va appeler l'affichage des items Pour que ça apparaisse sur le screen.
Il faudra ensuite gérer en fonction de la taille de l'image et la position du drop Une manière de récupérer le drop dans l'inventaire par le personnage

Petite chose : Corriger le sélecteur jaune en fonction de l'objet sélectionné dans l'inventaire , Enquêter sur la place de l'Admin Dagger dans l'inventaire



Finaliser  Le Drop des armes En faisant attention A ce que chaque classe soit responsable de ces éléments. C'est à dire les armes s'occupent des armes les drops s'occupent des drops et les personnages s'occupent des personnages

Weapon va s'occuper des mutations Des armes à chaque fois qu'un nouveau drop va se faire Avec la fonction mutate. On pourra aggrémenter l'enum de la mutation avec autant de valeurs que souhaité pour donner de nouvellles perspectives aux armes et a leurs mutations.

Donc au niveau du drop:

- main player tape un personnage
- on détermine dans personnage_manager quels sont les personnages morts. 
- S'il était pas encore dans la liste des personnages morts on l'ajoute et on en fait un drop ( a partir de son arme équipée pour plus de réalisme ou une arme random au choix.)
- C'est le weapon qui va s'occuper de la partie mutate pour changer les valeur de l'arme qui sera droppée.
- Ensuite l'arme sera passée ( toujours depuis la fonction de la mort de personnage dans personnage_manager ) au gestionnaire des drops pour en créer un nouveau.
- F permettra toujours de le récupérer mais il faut que cette capacité ( F ) soit propre au Personnage et non pas au drop, au manager ou autre. ( c'est lui qui réalise l'action ).
- Permettre avec V de vendre l'arme actuellement selectionnée contre une potion ( c'est toujours le personnage qui réalise la vente, ou alors un VenteManager si besoin ).

# Devoirs du 14/11

Réaliser la consommation des potions stackées.
Attention La consommation Doit se passer pour tous les objets stackables pas que les potions.
Trouver une image de potion Et travailler l'affichage Du nombre de stack dans l'inventaire.

- Gagner du gold au kill
- Afficher une couleur de fond selon la rareté d'un objet dans l'inventaire
- Bonus: Bossrr sur des salles "Forge" ou on peut payer un mutate.

Devoirs du 22/11

Phagociter petit a petit l'affichage et la gestion des ennemis de main_game dans Battlefield.
L'objectif: Faire une succession de room de type battlefield.
Si un element est suceptible d'apparaitre ou d'être caculé ailleurs, le mettre dans Room
Si c'est propre a un champ de bataille -> dans Battlefield.
On aimerais donc que le battlefield:
- Créé les ennemis
- Récupère le main player ( pour la Room entière )
- Affiche la room
- Demande l'affichage du players, demande l'affichage au reste des personnages de self._pm ( normalement code récupérer dans main_game )
- Faut récupérer pm dans main_game pour le moment pour gérer les collision.
- On va demander a la room de récupérer les evenements
- Battlefield va gérer les collisions et les morts selon ces évenements
- On doit donc avoir une fonction dans room ( genre check_events ) 
def check_event(self, events):
    pass / return NotImplementedError()
et dans Battlefield
def check_event(self, events):
# check les collisions et autres touches de la salle.
- Le battlefield doit aussi gérer la condition de fin
- main_game fera alors un check_is_finished() et a la fin, nouveau battlefield.

- si ça ça marche, on pourra embrayer sur un Village et faire une alternance ( combat / village )
