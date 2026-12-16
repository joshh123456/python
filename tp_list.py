
note = [10.0,7.5,15.0,12.0]

somme=0
min = note[0]
for i in note:
    somme += i
    if i<min:
        min = i



print(f"la somme est {somme/len(note)}")
print(f"la valeur minimal est {min}")


'''
a = [55,66,77,88]
somme=0
i=0
while i<len(a):
    somme += a[i]
    i+=1

print(somme)
'''