chaine = "sAlut A tOus. bienvenue a l'isen"

voyelle = ["a","e","y","u","i","o"]
compteur=0 

for e in chaine:
    e = e.lower()
    if e in voyelle:
        compteur +=1

print(compteur)

print(chaine[:-20], "bienvenue en cycle CIR")

print(chaine[::-1])