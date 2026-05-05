import random
import time
import matplotlib.pyplot as plt
import pandas as pd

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
        #print(ligne)
    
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
        #afficher_grille()
        time.sleep(0.5)
  
def simulation(turn:int):
    global dronex, droney, objectifx, objectify
    dronex, droney = 0, 0
    objectifx, objectify = 4, 4
    turn_counter = 0
    for tour in range(turn):
        if (dronex, droney) == (objectifx, objectify):
            return turn_counter
        deplacer_objectif()
        deplacer_drone()
        turn_counter += 1
        #afficher_grille()
    return turn_counter


turn_counters = []
for i in range(100):
    turn_counters.append(simulation(50))
    
nb_simulations:int = len(turn_counters)

nb_turns = []
for i in range(nb_simulations):
    nb_turns.append(i)

average_turns = sum(turn_counters) / nb_simulations

plt.plot(nb_turns, turn_counters, label='Tours par simulation')
plt.xlabel('Nombre de simulation')
plt.ylabel('Nombre de tours')
plt.title('Tours par simulation')
plt.legend()

plt.savefig('testplot.png')
plt.close()

df = pd.DataFrame({'Simulation': nb_turns, 'Tours': turn_counters})
df.to_csv('simulation_results.csv', index=False)