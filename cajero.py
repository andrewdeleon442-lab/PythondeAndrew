solicitar=0
saldo=0
usuario=""
C=""
P=""
def crear_cuenta(C):
    numero = input("Ingrese el numero de cuenta a crear: ").strip()
    if not numero.endswith(".txt"):
        numero += ".txt"
    try:
        with open(numero, 'w') as f:
            f.write("DATOS PERSONALES:\n")
            f.write(input(usuario))
            f.write(input(P))
        print(f"cuenta guardada como {numero}.")
        menu_principal()
    except:
        print("Error al guardar el grafo.")
        return()
def leer():
    numero = input("Ingrese el numero de la cuenta a cargar: ").strip()
    if not numero.endswith(".txt"):
        numero += ".txt"
    try:
        with open(numero, 'r') as f:
            lineas = f.readlines()
        modo = None
        for linea in lineas:
            linea = linea.strip()
            if linea == "NUMEROS:":
                modo = "numeros"
            elif linea == "USUARIO:":
                modo = "usuario"
        print(f"¡¡Bienvenida cuenta!! {numero}")
        menu_principal() 
    except:
        print("Error al cargar la cuenta.")
        return None

def solicitar_pin():
    global solicitar
    solicitar=int(input("Ingrese el pin: "))

def consultar_saldo():
    print(f"Saldo disponible: Q.{saldo:.2f}")

def deposito_saldo():
    global saldo
    print("MENÚ DE DEPOSITOS")
    print("1. Deposito propio")
    print("2. Deposito a terceros")
    print("3. volver")
    opc3=int(input(print("Seleccione una opcion")))
    if opc3==1:
        deposito=float(input("Ingrese el saldo a depositar: Q."))
        saldo=saldo+deposito
    elif opc3==2:
        leer() 
        deposito=float(input("Ingrese el saldo a depositar: Q."))
        saldo=saldo+deposito
    elif opc3==3:
        menu_principal()
    else:
        print("Ingrese una opcion valida")
        return
def retiro_saldo():
    global saldo
    while True:
        print("Opciones de retiro:")
        print("1. 100")
        print("2. 200")
        print("3. 300")
        print("4. 500")
        print("5. 1000")
        print("6. Monto variable")
        print("7. Cancelar")
        opc = int(input("Seleccione la opción de retiro: "))
        print()
        if opc in [1, 2, 3, 4, 5]:
            monto = [100, 200, 300, 500, 1000][opc - 1]
            if saldo >= monto:
                saldo -= monto
                print(f"Retiro exitoso: Q.{monto}")
            else:
                print("Saldo insuficiente.")
        elif opc == 6:
            monto = int(input("Ingrese el monto a retirar: Q."))
            if monto % 100 == 0:
                if saldo >= monto:
                    saldo -= monto
                    print(f"Retiro exitoso: Q.{monto}")
                    print()
                else:
                    print("Saldo insuficiente.")
                    print()
            else:
                print("Monto inválido. Debe ser múltiplo de 100.")
                print()
        elif opc == 7:
            print("Operación cancelada.")
            break
        else:
            print("Opción no válida.")

def menu_principal():
    opc2=0
    while opc2!=4:
        print("Seleccione una opcion")
        print("1. Consultar saldo")
        print("2. Deposito monetario")
        print("3. Retiro monetario")
        print("4. Salir del sistema")
        print("5. Seleccionar cuenta")
        opc2=int(input("Ingrese una opcion"))
        print()
        if opc2==1:
            consultar_saldo()
        elif opc2==2:
            deposito_saldo()
        elif opc2==3:
            retiro_saldo()
        elif opc2==4:
            print("Saliendo del sistema...")
            break
        elif opc2==5:
            menu_cuentas()
        else:
            print("Ingrese una opcion valida")
def menu_cuentas():
    print("1.Crear cuenta")
    print("2.Abrir cuenta")
    opc=int(input("Seleccione una opcion: "))
    if opc == 1:
        crear_cuenta(C)
    elif opc==2:
        leer()
    else:
        print("Ingrese una opcion correcta")
        return
if __name__ == "__main__":
    menu_cuentas()