opc=1
while opc!=0:
    palabra=str(input("Ingrese una palabra: "))
    vocales=["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]
    cont=0
    if len(palabra)>0:
        for i in palabra:
            if i in vocales:
                cont+=1
    print()
    print(f"La palabra {palabra} tiene {cont} vocales")
    print()
    opc=int(input("Ingrese 1 para continuar o 0 para salir: "))
    print()