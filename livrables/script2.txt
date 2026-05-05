import random
import time

start_message = """

,------------------------------------------.
`-----------------------------------------. |
,-----. ,-----.  ,----. ,-.  ,-.,------.  | | ,-. ,-. ,----. ,-----.  ,----.
`----. |`----. |`----. |`--` | |`------'  `-' `-' | |'----. |`----. |'------`
,-.  | |,----' |,-.  | |,---.| |,------.  ,-. ,-. | |,----' |,----' |.-----.
| |  | || ,-. < | |  | || || ` || ,----'  | | | | | || ,--. || ,-. <  `---. |
| `--' || |  | || `--' || | |  || `----.  | `-' `-' || |  | || |  | |.----' |
`-----' `-'  `-' `----' `-'  | |`------'  `----^----'`-'  `-'`-'  `-' `----'
                             | `--------------------------------------------.
                              `---------------------------------------------'
"""

success_message = """
                                                    ,---,  
                                                 ,`--.' |  
    ,---,.                                       |   :  :  
  ,'  .'  |                                      '   '  ;  
,---.' .' |  __  ,-.                      ,---.  |   |  |  
|   |  |: |,' ,'/ /|              .---.  '   ,'| '   :  ;  
:   :  :  /'  | |' | ,--.--.    /.  ./| /   /   ||   |  '  
:   |    ; |  |   ,'/       | .-' . ' |.   ; ,. :'   :  |  
|   :    | '  :  / .--.  .-. /___/ |: |'   | |: :;   |  ;  
|   |   . ||  | '   |___/: . .   |  ' .'   | .; :`---'. |  
'   :  '; |;  : |   ," .--.; ||   |   '|   :    | `--..`;  
|   |  | ; |  , ;  /  /  ,.  | |   |    |   |  / .--,_     
|   :   /   ---'  ;  :   .'   | |   | |  `----'  |    |`.  
|   | ,'          |  ,     .-./  '---"           `-- -`, ; 
`----'             `--`---'                        '---`"  
                                                           
"""

grille = [
    [".", ".", ".", ".", "."],
    [".", ".", ".", ".", "."],
    [".", ".", ".", ".", "."],
    [".", ".", ".", ".", "."],
    [".", ".", ".", ".", "."]
]
dronex, droney = 0, 0
objectifx, objectify = 4, 4

def afficher_grille():
    for i in range(len(grille)):
        ligne = ""
        for j in range(len(grille[0])):
            if i == dronex and j == droney:
                ligne += "D "
            elif i == objectifx and j == objectify:
                ligne += "O "
            else:
                ligne += ". "
        print(ligne)
    print()
    
def deplacer_objectif():
    global objectifx, objectify
    direction = random.choice([(1,0), (-1,0), (0,1), (0,-1)])
    nx = objectifx + direction[0]
    ny = objectify + direction[1]
    # À COMPLÉTER : empêcher l’objectif de sortir de la grille
    if 0 <= nx < len(grille) and 0 <= ny < len(grille[0]):
        objectifx, objectify = nx, ny

def deplacer_drone():
    global dronex, droney, objectifx, objectify
    # À COMPLÉTER : déplacer le drone vers l’objectif
    if (dronex, droney) != (objectifx, objectify):
        if dronex < objectifx:
            dronex += 1
            return;
        elif dronex > objectifx:
            dronex -= 1
            return
        if droney < objectify:
            droney += 1
            return;
        elif droney > objectify:
            droney -= 1
            return;
        
    if 0 <= dronex < len(grille) and 0 <= droney < len(grille[0]):
        afficher_grille()
        time.sleep(0.5)
  
def simulation():
    print(start_message)
    print("Le drone va chercher à atteindre son objectif...")
    print("------------------------")
    turn = 20
    turn_counter = 0
    for tour in range(turn):
        print(f'Tour {turn_counter}/{turn}')
        if (dronex, droney) == (objectifx, objectify):
            print(success_message)
            return
        deplacer_objectif()
        deplacer_drone()
        time.sleep(1)
        turn_counter += 1
        afficher_grille()
    print("Le drone n'a pas pu atteindre son objectif...")  

simulation()
