import random

a = int(input("entrez un nombre : "))
nb = random.randint(0,100)
while a != nb:
    if a > nb:
        print("le nb est plus petit")
    else:
        print("le nb est plus grand")

    a = int(input("entrez un nombre : "))
print(f"vous avez gagne le nombre est {a}")

