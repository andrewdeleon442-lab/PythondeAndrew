nombre=[]
telefono=[]
email=[]
opc=""
f=0
while True:
    nombre.append(input("Ingrese el nombre: "))
    telefono.append(input("Ingrese el numero de telefono: "))
    email.append(input("Ingrese el email del usuario: "))
   
    print("Desea ingresar un nuevo contacto? S/N")
    opc=input()
    if opc=="N":
        break
while opc == "S":
    print(nombre, telefono, email)