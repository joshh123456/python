message = input("Entrez votre message : ")
decalage = int(input("Entrez le décalage : "))

resultat = ""

for lettre in message.upper():
    if lettre.isalpha():
        nouvelle_lettre = chr((ord(lettre) -65 + decalage) % 26 + 65)
        resultat += nouvelle_lettre
    else:
        resultat += lettre

print("Message chiffre :", resultat)