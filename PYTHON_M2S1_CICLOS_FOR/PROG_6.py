#PROGRAMA 6
#Sandra Denis Almejo Contreras
#Contar el total de adultos apartir de 20 edades leidas
adultos=0
for x in range(20):
    edad=int(input("Ingresa tu edad"))
    if edad>=18:
        adultos=adultos+1
print("El total de adultos fueron",adultos)
print("FIN DEL PROGRAMA")