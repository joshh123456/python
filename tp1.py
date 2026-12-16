

def somme_double(somme, interet):
    i = 0
    n_somme = somme * 2
    while somme < n_somme:
        somme = somme * (1+interet/100)
        i += 1

    return  i, somme

somme_depart= float(input("entrez la somme de depart : "))
interet = float(input("entrez l'interet du placement : "))

a,b=somme_double(somme_depart, interet)

print(f"la somme aura double dans {a} annees et sera de {b}")
