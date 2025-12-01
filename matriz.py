import random
opc = 1
def solicitarEntero(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
            if valor <= 0:
                raise ValueError("El número debe ser mayor que cero.")
            return valor
        except ValueError as e:
            print(f"Error: {e}")
def generarMatriz(filas, columnas):
    return [[random.randint(0, 100) for _ in range(columnas)] for _ in range(filas)]
def mostrarMatriz(matriz):
    print("Matriz generada:")
    for fila in matriz:
        print("\t".join(f"{num:3}" for num in fila))
def sumaTotal(matriz):
    return sum(sum(fila) for fila in matriz)
def sumaPares(matriz):
    return sum(num for fila in matriz for num in fila if num % 2 == 0)
def sumaImpares(matriz):
    return sum(num for fila in matriz for num in fila if num % 2 != 0)
def sumaColumnas(matriz):
    columnas = len(matriz[0])
    return [sum(matriz[fila][col] for fila in range(len(matriz))) for col in range(columnas)]
def sumaFilas(matriz):
    return [sum(fila) for fila in matriz]
def sumaDiagonalPrincipal(matriz):
    return sum(matriz[i][i] for i in range(min(len(matriz), len(matriz[0]))))
def transpuesta(matriz):
    return [list(col) for col in zip(*matriz)]
def principal():
    print("Generador de matriz aleatoria con análisis")
    print()
    filas = solicitarEntero("Ingrese el número de filas: ")
    columnas = solicitarEntero("Ingrese el número de columnas: ")
    print()
    matriz = generarMatriz(filas, columnas)
    mostrarMatriz(matriz)
    print(f"Suma total de elementos: {sumaTotal(matriz)}")
    print()
    print(f"Suma de números pares: {sumaPares(matriz)}")
    print()
    print(f"Suma de números impares: {sumaImpares(matriz)}")
    print()
    print("Suma por columna:")
    print()
    for i, suma in enumerate(sumaColumnas(matriz)):
        print(f"Columna {i + 1}: {suma}")
    print("Suma por fila:")
    for i, suma in enumerate(sumaFilas(matriz)):
        print(f"Fila {i + 1}: {suma}")
    print(f"Suma de la diagonal principal: {sumaDiagonalPrincipal(matriz)}")
    print()
    print("\nTranspuesta de la matriz:")
    mostrarMatriz(transpuesta(matriz))
while True:
    opc = int(input("¿Desea ingresar una matriz? 1 para sí, 0 para no: "))
    if opc == 1:
        principal()
    else:
        break