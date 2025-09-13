#PROGRAMA 2
#Sandra Denis Almejo Contreras
#Leer 12 calificaciones y obtener su promedio
suma=0
divi=0
for num in range(0,12):
    cal=float(input("Ingresa una calificacion"))
    suma=suma+cal
    divi=suma/12
print("El promedio de las 12 calificaciones es de",divi)
print("FIN DEL PROGRAMA")