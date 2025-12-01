opc=1
while opc!=0:
    print("1. Convertir de Celsius a Fahrenheit")
    print("2. Convertir de Fahrenheit a Celsius")
    print("0. Salir")
    opc=int(input("Ingrese una opcion: "))
    print()
    if opc==1:
        c=float(input("Ingrese la temperatura en Celsius: "))
        f=(c*9/5)+32
        print(f"La temperatura en Fahrenheit es: {f:.2f}°F")
        print()
    elif opc==2:
        f=float(input("Ingrese la temperatura en Fahrenheit: "))
        c=(f-32)*5/9
        print(f"La temperatura en Celsius es: {c:.2f}°C")
        print()
    elif opc==0:
        print("Saliendo del programa...")
        print()
    else:
        print("Opcion no valida, intente de nuevo.")
        print()