
#variable nombre con input haciendo peticion del prodcuto
nombre = input("Ingresa el producto: ")

#ciclo while 
while True:
    try:
        precio = float(input("ingresa su precio: "))
        break
    except ValueError:
        print("Debe ser valores numericos")
#repite el mismo ciclo while 
while True:
        try:
            cantidad = int(input("ingresa la cantidad: "))
            break
        except ValueError:
            print("ingresa valores numericos")


costo_total = precio * cantidad

print(f"\n el producto: {nombre},\n precio: {precio},\n cantidad: {cantidad}, \n Valor total {costo_total}")


