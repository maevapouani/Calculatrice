print("Bienvenue dans ma calculatrice !")

nombre1 = float(input("Entrez le premier nombre : "))
nombre2 = float(input("Entrez le deuxième nombre : "))

addition = nombre1 + nombre2
soustraction = nombre1 - nombre2
multiplication = nombre1 * nombre2

print("Résultat de l'addition :", addition)
print("Résultat de la soustraction :", soustraction)
print("Résultat de la multiplication :", multiplication)

if nombre2 != 0:
    division = nombre1 / nombre2
    print("Résultat de la division :", division)
else:
    print("Impossible de diviser par zéro !")