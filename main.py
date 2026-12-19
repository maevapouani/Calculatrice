import math
nombre1 = float(input("Entrez le premier nombre : "))
nombre2 = float(input("Entrez le deuxième nombre : "))

print("\n--- Résultats ---")

addition = nombre1 + nombre2
soustraction = nombre1 - nombre2
multiplication = nombre1 * nombre2

print("Addition :", addition)
print("Soustraction :", soustraction)
print("Multiplication :", multiplication)

if nombre2 != 0:
    division = nombre1 / nombre2
    print("Division :", division)
else:
    print("Division impossible : division par zéro !")

if nombre1 >= 0:
    racine = math.sqrt(nombre1)
    print("Racine carrée du premier nombre :", racine)
else:
    print("Impossible de calculer la racine carrée d'un nombre négatif !")