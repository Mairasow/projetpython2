# TAF II
mois = int(input("Entrez le numéro du mois (1-12) : "))

if mois in [12, 1, 2]:
    print("Hiver")
elif mois in [3, 4, 5]:
    print("Printemps")
elif mois in [6, 7, 8]:
    print("Été")
elif mois in [9, 10, 11]:
    print("Automne")
else:
    print("Mois invalide (doit être entre 1 et 12)")
