
laberinto = [
    ['F', 1, 1, 3, 0, 1, 1, 1, 4],
    [3,   0, 0, 1, 0, 1, 0, 0, 1],
    [1,   1, 0, 1, 1, 1, 1, 0, 1],
    [0,   1, 0, 1, 0, 0, 1, 0, 1],
    [1,   1, 1, 1, 1, 1, 3, 1, 1],
    [3,   0, 1, 0, 0, 0, 1, 0, 1],
    [1,   1, 1, 1, 3, 1, 1, 1, 1],
    [1,   0, 0, 1, 0, 1, 0, 0, 4],
    ['I', 1, 3, 1, 0, 1, 1, 1, 1],
]

FILAS = 9
COLUMNAS = 9
PUNTOS_MINIMOS = 23

filaInicio, colInicio = 8, 0
filaFin, colFin = 0, 0

movimientos = [(-1, 0), (0, 1), (1, 0), (0, -1)]

visitado = [[False for _ in range(COLUMNAS)] for _ in range(FILAS)]

camino = []

def obtenerValor(fila, col):
    valor = laberinto[fila][col]
    if valor == 'I' or valor == 'F':
        return 1
    return valor


def esValida(fila, col):
    if fila < 0 or fila >= FILAS or col < 0 or col >= COLUMNAS:
        return False
    if obtenerValor(fila, col) == 0:
        return False
    if visitado[fila][col]:
        return False
    return True


def backtracking(fila, col, puntos):
    if fila == filaFin and col == colFin:
        if puntos >= PUNTOS_MINIMOS:
            return True
        else:
            return False

    for mov in movimientos:
        nuevaFila = fila + mov[0]
        nuevaCol = col + mov[1]

        if esValida(nuevaFila, nuevaCol):
            visitado[nuevaFila][nuevaCol] = True
            camino.append((nuevaFila, nuevaCol))
            puntos_nuevos = puntos + obtenerValor(nuevaFila, nuevaCol)

            if backtracking(nuevaFila, nuevaCol, puntos_nuevos):
                return True

            camino.pop()
            visitado[nuevaFila][nuevaCol] = False

    return False


def mostrarLaberinto():
    print("Laberinto original:")
    for fila in laberinto:
        print(fila)
    print()


def mostrarCamino():
    print("Camino encontrado (marcado con *):")
    copia = []
    for f in range(FILAS):
        fila_copia = []
        for c in range(COLUMNAS):
            fila_copia.append(laberinto[f][c])
        copia.append(fila_copia)

    for (f, c) in camino:
        if (f, c) != (filaInicio, colInicio) and (f, c) != (filaFin, colFin):
            copia[f][c] = str(copia[f][c]) + "*"

    for fila in copia:
        print(fila)
    print()


mostrarLaberinto()

visitado[filaInicio][colInicio] = True
camino.append((filaInicio, colInicio))
puntos_iniciales = obtenerValor(filaInicio, colInicio)

print("Buscando un camino con backtracking...")
print()

encontrado = backtracking(filaInicio, colInicio, puntos_iniciales)

if encontrado:
    totalPuntos = 0
    for (f, c) in camino:
        totalPuntos += obtenerValor(f, c)

    print("-------EL RATON LOGRO SALIR DEL LABERINTO---------")
    print("Puntos totales:", totalPuntos)
    print("Camino recorrido:", camino)
    print()
    mostrarCamino()
else:
    print("-------EL RATON NO LOGRO SALIR DEL LABERINTO---------")
    print("No existe un camino que sume 23 puntos o mas")