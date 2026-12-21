numeros = [12, 7, 5, 20, 33, 8, 14, 9]
suma_parells = 0
comptador_senars = 0

for n in numeros:
    if n % 2 == 0:
        print(f"Parell trobat: {n}")
        suma_parells += n
    else:
        comptador_senars += 1

print(f"La suma dels parells és: {suma_parells}")
print(f"Tota de numeros totals: {comptador_senars}")
