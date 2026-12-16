
import random

plateau = [[1,2,3],[4,5,6],[7,8,9]]

items = ["piege", "potion", "enemie"]

x=0
y=0
etage = 1
pv = 10

while True:
    case=True

    if x<2:
        prochaincoup1=plateau[x+1][y]
    else:
        prochaincoup1="Impossible"

    if y<2:
        prochaincoup2=plateau[x][y+1]
    else:
        prochaincoup2="Impossible"

    print(f"case actuel : {plateau[x][y]} etage : {etage}")
    print("")

    choix = input(f" bas : case {prochaincoup1}         droite : case {prochaincoup2}\n")

    if choix == "bas" or choix == "droite":

        if choix == "bas":
            if x<2:
                x+=1
            else:
                print("Impossible d'aller plus bas")
                continue

        if choix == "droite":
            if y<2:
                y+=1
            else:
                print("Impossible d'aller plus à droite")
                continue

        if x==2 and y==2:
            x=0
            y=0
            etage +=1
            print(f"etage suivant !!!!! (étage : {etage})")

        if case == True:
            item = items[(random.randint(0,2))]

            if item == "piege":
                print("vous avez recu un piege")
                pv-=random.randint(1,3)

            if item =="potion":
                print("vous avez recu une potion")
                pv+=random.randint(1,2)

            if item == "enemie":
                if pv < random.randint(1,8):
                    pv = 0
                else:
                    print("vous avez vaincu l'enemie")

            if pv<=0:
                print("vous etes mort par un enemie")
                break
            else:
                print(f"vous avez {pv} pv restant")

            print(" ")
            print(" ")
            print("----------------------------------------------------------------------")

    else:
        print("choix invalide")
