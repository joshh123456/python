age = input("quelle est votre age")

prix=0

if int(age)<5:
    prix = 0
else:
    if int(age)<18:
        prix = 4
    else:
        if input("etes vous etudiant oui/non").lower() == "oui":
            prix=5
        elif input("avez vois un emploi oui/non").lower() == "non":
            prix = 2
        else:
            prix = 10

print(prix)

