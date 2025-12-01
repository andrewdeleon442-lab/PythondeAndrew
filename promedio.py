alumnos = []
notas_logica = []
notas_matematicas = []
notas_algoritmos = []
notas_introduccion = []
opc = 1
def agregarAlumno():
    nombre = input("Ingrese el nombre del alumno: ")
    alumnos.append(nombre)
    nota_logica = float(input("Ingrese la nota de lógica: "))
    nota_matematicas = float(input("Ingrese la nota de matemáticas: "))
    nota_algoritmos = float(input("Ingrese la nota de algoritmos: "))
    nota_introduccion = float(input("Ingrese la nota de introducción: "))
    notas_logica.append(nota_logica)
    notas_matematicas.append(nota_matematicas)
    notas_algoritmos.append(nota_algoritmos)
    notas_introduccion.append(nota_introduccion)
def mostrarAlumno(i):
    print(f"\nAlumno {i+1}: {alumnos[i]}")
    print(f"Lógica: {notas_logica[i]}")
    print(f"Matemáticas: {notas_matematicas[i]}")
    print(f"Algoritmos: {notas_algoritmos[i]}")
    print(f"Introducción: {notas_introduccion[i]}")
    promedio = (notas_logica[i] + notas_matematicas[i] + notas_algoritmos[i] + notas_introduccion[i]) / 4
    print(f"Promedio: {promedio:.2f}")
    if promedio <= 60:
        print("Resultado: Reprobado")
    elif promedio <= 80:
        print("Resultado: Aprobado")
    else:
        print("Resultado: Aprobado con honores")
    print()
while opc == 1:
    agregarAlumno()
    mostrarAlumno(len(alumnos) - 1)
    opc = int(input("¿Desea agregar otro alumno? 1 Sí, 2 No: "))