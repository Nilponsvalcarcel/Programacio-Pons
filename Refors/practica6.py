secreta = ["R", "V", "B", "G"]
jugades = [
    ["R", "B", "V", "G"],
    ["N", "V", "B", "R"],
    ["R", "V", "B", "G"]
]


jugades[1][0] = "G"
print(f"Jugada 1 modificada: {jugades[1]}")


for fila in range(3):
    plens = 0
    for col in range(4):
        if jugades[fila][col] == secreta[col]:
            plens += 1
    print(f"Jugada {fila}: {plens} plens")
