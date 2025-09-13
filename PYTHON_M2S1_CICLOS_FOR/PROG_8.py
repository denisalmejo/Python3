#PROGRAMA 8
#Sandra Denis Almejo Conteras
#Listas de productos de una ferreteria
descripcion=["Tornillos","Clavos","Martillos","Tubos","Desarmadores","Lijas","Cables","Guantes","Carretillas","Tuercas"]
cantidad=["30","25","3","9","4","18","5","7","2","37"]
precio=["11","7","450","95","130","18","62","85","1260","20"]
for art in range(10):
    print(cantidad[art],descripcion[art],"$"+str(precio[art]))
print("FIN DEL PROGRAMA")