isr=1.05
iva=1.12
bruto=0 
bienyservicio=0
isrt=0 
ivat=0 
impuestos=0 
total=0 
while true:
    bien=float(input("Monto de bienes "))
    servicio=float(input("Monto servicio: "))
    bienyservicio=bien+servicio
    bruto=bienyservicio/iva
    isrt=bruto*0.05
    ivat=bruto*0.12
    impuestos=isrt+ivat
    total=bruto+isrt+ivat
    continuar=int(input("Ingresar otar factura=1: "))
    if (continuar=1):
        continue
    else:
        break
print(impuestos)
print(total)
        
