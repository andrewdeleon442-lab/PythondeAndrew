isr=1.05
iva=1.12
bien=float(input("Monto de bienes "))
servicio=float(input("Monto servicio: "))
bienyservicio=bien+servicio
bruto=bienyservicio/iva
isrt=bruto*0.05
ivat=bruto*0.12
impuestos=isrt+ivat
total=bruto+isrt+ivat
print(impuestos)
print(total)