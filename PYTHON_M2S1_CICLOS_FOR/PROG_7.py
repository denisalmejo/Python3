#PROGRAMA 7
#Sandra Denis Almejo Contreras
#Leer 20 numeros y contar cuantos fueron positvos y cuantos negativos
positivo=0
negativo=0
for num in range(20):
    numero=int(input("Ingrese un numero"))
    if numero>0:
        positivo=positivo+1
    if numero<0:
        negativo=negativo+1
print("El total de numeros positivos fueron",positivo)
print("El total de numeros negativos fueron",negativo)
print("FIN DEL PROGRAMA")