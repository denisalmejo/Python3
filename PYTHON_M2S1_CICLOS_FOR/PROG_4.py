#PROGRAMA 4
#Sandra Denis Almejo Contreras
#Mostrar la tabla de multiplicar de un numero leido
multi=0
numero=int(input("Ingresa un numero"))
for num in range(1,11):
    multi=numero*num
    print(numero,"x",num,"=",multi)
print("FIN DEL PROGRAMA")