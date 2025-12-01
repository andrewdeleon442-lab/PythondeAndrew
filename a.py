import datetime
fechanacimientostr=input("Ingrese su fecha de nacimiento (dd/mm/aaaa): ")
fechahoy = datetime.date.today()
fechanacimiento=datetime.datetime.strptime(fechanacimientostr,"%d/%m/%Y").date()
diferencia=fechahoy-fechanacimiento
años=diferencia.days//365
meses=(diferencia.days%365)//30
dias=(diferencia.days%365)%30
print(f"Usted tiene {años} años, {meses} meses y {dias} días")