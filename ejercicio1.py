import time
laberinto = [
    [1,  1,  1,  1,  0,  1,  1,  1,  1],
    [-2, 0,  0, -1,  0,  1,  0,  1,  0],
    [1,  1,  0,  1,  1,  1,  0,  1,  0],
    [0,  1,  0, -1,  0,  0,  0, -1,  0],
    [1,  1,  1,  1,  1,  1,  1,  1,  0],
    [-1, 0,  0,  0,  0,  0,  0,  1,  1],
    [1,  1,  1,  1, -1,  1,  1,  1,  0],
    [1,  0,  0,  1,  0,  1,  0,  1,  0],
    [1,  1, -1,  1,  1,  1,  0,  1,  1]
]
FILAS = 9
COLUMNAS = 9
inicio = (8, 0)
final = (0, 0)
vidas_iniciales = 3
movimientos = [
    (1, 0),  
    (0, 1),  
    (-1, 0), 
    (0, -1)  
]
visitado = [[False for _ in range(COLUMNAS)] for _ in range(FILAS)]
camino = []

def mostrar_laberinto():
    print("\nLABERINTO ORIGINAL\n")
    for i in range(FILAS):
        for j in range(COLUMNAS):
            if (i, j) == final:
                print(" F ", end="")
            elif (i, j) == inicio:
                print(" I ", end="")
            else:
                print(f"{laberinto[i][j]:2}", end=" ")
        print()

def backtracking(fila, columna, vidas):
    print(
        f"Posición: ({fila},{columna}) "
        f"-> Vidas restantes: {vidas}"
    )
    time.sleep(0.2)
    if (fila, columna) == final:
        camino.append((fila, columna))
        return True
    visitado[fila][columna] = True
    camino.append((fila, columna))
    for df, dc in movimientos:
        nf = fila + df
        nc = columna + dc
        if 0 <= nf < FILAS and 0 <= nc < COLUMNAS:
            if not visitado[nf][nc]:
                valor = laberinto[nf][nc]
                if valor == 0:
                    continue
                nuevas_vidas = vidas
                if valor == -1:
                    nuevas_vidas -= 1
                elif valor == -2:
                    nuevas_vidas -= 2
                if nuevas_vidas < 1:
                    continue
                if backtracking(nf, nc, nuevas_vidas):
                    return True
    camino.pop()
    visitado[fila][columna] = False
    return False

def mostrar_solucion():
    matriz_solucion = [["." for _ in range(COLUMNAS)]
                       for _ in range(FILAS)]
    for fila, columna in camino:
        matriz_solucion[fila][columna] = "*"
    matriz_solucion[inicio[0]][inicio[1]] = "I"
    matriz_solucion[final[0]][final[1]] = "F"
    print("\nMATRIZ SOLUCIÓN\n")
    for fila in matriz_solucion:
        print(" ".join(fila))

print("=" * 60)
print("salida del laberinto")
print("=" * 60)
mostrar_laberinto()
print("\nBuscando salida...\n")
encontrado = backtracking(
    inicio[0],
    inicio[1],
    vidas_iniciales
)
print("\n" + "=" * 60)
if encontrado:
    print("Resultado: el raton encontro la salida")
    print("\nCamino encontrado:\n")
    for paso in camino:
        print(paso)
    mostrar_solucion()
else:
    print("Resultado: no existe ningun camino válido")