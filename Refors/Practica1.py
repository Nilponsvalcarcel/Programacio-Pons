print("")
nom=str(input("Nom: "))
entrades=int(input("Quantes entrades vols? "))
preuentrada=float(input("preu per entrada: "))
preutotal=float(entrades*preuentrada)
print("El preu total de les entrades és: ", preutotal, "euros")
if entrades>=4:
    print("Descompte aplicat!")
    preutotal=preutotal-5
    print("Hola", nom + ",", "el total a pagar es: ", preutotal, "euros")
else:
    entrades<4
    print("Sense descompte")
    print("Hola", nom + ",", "el total a pagar es: ", preutotal, "euros")