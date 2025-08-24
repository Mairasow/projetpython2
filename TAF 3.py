n = int(input("Entrez un nombre entier positif : "))

somme = 0
calcul = ""
for i in range(1, n+1):
    somme += i
    calcul += str(i) + (" + " if i < n else "")

print("Calcul effectué :", calcul, "=", somme)
print("La somme des entiers de 1 à", n, "est :", somme)
