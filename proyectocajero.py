solicitar=0
saldo=0
C=0
def crear_cuenta():
    nombre = input("Ingrese el numero de cuenta a crear: ").strip()
    if not nombre.endswith(".txt"):
        nombre += ".txt"
    try:
        with open(nombre, 'w') as f:
            f.write("DATOS PERSONALES:\n")
            f.write("")
        print(f"cuenta guardada como {nombre}.")
    except:
        print("Error al guardar el grafo.")
def leer():
    try:
        with open("archivo_demo.txt","r") as f:
            print("Contenido:")
            for linea in f:
                print(linea.strip())
    except:
        print("No se pudo leer el archivo.")

def solicitar_pin():
    global solicitar
    solicitar=int(input("Ingrese el pin: "))

def consultar_saldo():
    print(f"Saldo disponible: Q.{saldo:.2f}")

def deposito_saldo():
    global saldo
    deposito=float(input("Ingrese el saldo a depositar: Q."))
    saldo=saldo+deposito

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
        else:
            print("Ingrese una opcion valida")

if __name__ == "__main__":
    solicitar_pin()
    while solicitar!=pin:
        print("Pin incorrecto, intente de nuevo")
        solicitar_pin()
    print()
    if solicitar==pin:
        print("Pin correcto")
        print()
        menu_principal()