# La variable grille est une liste composé de 5 listes chacun composé de 5 élements.
# Chaque élément est une string qui a comme valeur soit un ".", un "#", un "D" ou un "O".
grille = [
    [".", ".", ".", ".", "."],
    [".", "#", ".", ".", "."],
    ["D", ".", ".", ".", "O"],
    [".", ".", ".", "#", "."],
    [".", ".", ".", ".", "."]
]

# Des coordonnés du départ et de l'objectif sont fixés à des valeurs précises
# comprises dans la grille. Le départ est fixé à "D" et l'objectif à "O".
depart_x, depart_y = 2, 0
objectif_x, objectif_y = 2, 4

visites = set()

# La liste "directions" est compris de tuples qui nous permettent de se déplacer
# au sein de la grille, (bas, haut, gauche, droite).
directions = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]

# La fonction "afficher_grille" prend comme argument "x" et "y", qui sont les coordonnées du drone. 
# Elle affiche la grille en remplaçant le point par "D" à la position du drone.
def afficher_grille(x, y):
    for i in range(len(grille)):
        ligne = ""
        for j in range(len(grille[0])):
            if i == x and j == y:
                ligne += "D "
            else:
                ligne += grille[i][j] + " "
        print(ligne)
    print()

# La fonction "explorer" utilise une approche de recherche en largeur 
# pour explorer la grille à partir du point de départ.
def explorer():
    file = [(depart_x, depart_y)]

    while file:
        x, y = file.pop(0)
        afficher_grille(x, y)

        if (x, y) == (objectif_x, objectif_y):
            print("Le drone a atteint l'objectif !")
            return True

        if (x, y) not in visites:
            visites.add((x, y))

            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= nx < len(grille) and 0 <= ny < len(grille[0]):
                    if grille[nx][ny] != "#":
                        file.append((nx, ny))

    print("Le drone n'a pas atteint l'objectif.")
    return False

explorer()
