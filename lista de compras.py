nombre=[]
cantidad=[]
precio=[]
opc=1
while opc!=0:
    def agregar():
        nombre.append(input("Ingrese el nombre del producto: "))
        cantidad.append(int(input("Ingrese la cantidad del producto: ")))
        precio.append(float(input("Ingrese el precio del producto: ")))
        print()
    def mostrar():
        print("Productos agregados: ")
        for i in range(len(nombre)):
            print(f"Producto: {nombre[i]} | Cantidad: {cantidad[i]} | Precio: Q.{precio[i]:.2f}")
        print()
    def eliminar():
        prod=input("Ingrese el nombre del producto que desea eliminar: ")
        if prod in nombre:
            index=nombre.index(prod)
            nombre.pop(index)
            cantidad.pop(index)
            precio.pop(index)
            print("Producto eliminado")
        else:
            print("El producto no se encuentra en la lista")
        print()
    def buscar():
        prod=input("Ingrese el nombre del producto que desea buscar: ")
        if prod in nombre:
            index=nombre.index(prod)
            print(f"Producto: {nombre[index]} | Cantidad: {cantidad[index]} | Precio: {precio[index]}")
        else:
            print("El producto no se encuentra en la lista")
        print()
    def calcular_total():
        total=0
        for i in range(len(nombre)):
            total+=cantidad[i]*precio[i]
        print(f"El total de la compra es: Q.{total:.2f}")
        print() 
    print("1. Agregar producto")
    print("2. Eliminar producto")
    print("3. Buscar producto")
    print("4. Calcular total de la compra")
    print("0. Salir")
    print()
    mostrar()
    print()
    opc=int(input("Ingrese una opcion: "))
    print() 
    if opc==1:
        agregar()
    elif opc==2:
        eliminar()
    elif opc==3:
        buscar()
    elif opc==4:
        calcular_total()
    elif opc==0:
        print("Gracias por su preferencia")
    else:
        print("Opcion no valida")
        print()