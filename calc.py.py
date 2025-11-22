a = float(input("Entrez un nombre decimal: "))
b = float(input("Entrez un autre nombre decimal: "))

print("Menu d'opérations : +  -  *  /")
choix = input("Choisissez une opération : ")

try:
    if choix == "+":
        res = a + b
    elif choix == "-":
        res = a - b
    elif choix == "*":
        res = a * b
    elif choix == "/":
        res = a / b
    else:
        print("Opérateur invalide")
        exit()

    print("Le résultat de votre opération est :", res)

except ZeroDivisionError:
    print("Impossible de diviser par zéro.")
