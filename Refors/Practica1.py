print("")
nom=str(input("Introdueix el teu nom: "))
entrades=int(input("Introdueix el nombre d'entrades que vols comprar: "))
preuentrada=float(input("Introdueix el preu d'una entrada: "))
preutotal=float(entrades*preuentrada)
print("El preu total de les entrades és: ", preutotal, "€")
if preutotal>=4:
    print("Has comprat més de 4 entrades, t'aplica un descompte del 10%")
    preutotal=preutotal*0.9
    print("El preu total amb descompte és: ", preutotal, "€")