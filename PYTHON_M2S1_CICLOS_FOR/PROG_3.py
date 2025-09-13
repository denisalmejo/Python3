#PROGRAMA 3
#Sandra Denis Almejo Contreras
#Capturar 10 productos con precio y cantidad y al final sacar el total
multi=0
suma=0
for x in range(0,10):
    print("PRODUCTO NO:",x+1)
    cant=int(input("Ingresa cantidad"))
    precio=float(input("Ingresa el precio unitario"))
    multi=cant*precio
    suma=suma+multi
print("El total de la compra es de $",suma)
print("FIN DEL PROGRAMA")