x1=0
x2=0
x3=0
y=0
opc=1
def trinomio_al_cuadrado():
    print("Bienvenido, ingresa los valores para el trinomio ax^2+bx+c")
    print()
    x1=float(input('Ingrese el valor de x: '))
    x2=float(input("Ingrese el valor de a: "))
    x3=float(input("Ingrese el valor de b: "))
    num=float(input("Ingrese el valor de c: "))
    y=(x2*(x1*x1))+(x3*x1)+num
    print()
    print(f"El valor resultante equivale a: {y:.2f}")
    print()
while (opc==1):
    trinomio_al_cuadrado()
    opc=int(input("¿Ingresar otros valores? 1 Si, 0 No: "))
    print()