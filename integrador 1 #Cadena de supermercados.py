#Cadena de supermercados
#Consigna
#Una cadena de supermercados desea desarrollar un sistema para registrar la venta diaria
#de productos en distintas sucursales. Se sabe que se realizarán 25 ventas.
#Por cada venta se deben ingresar los siguientes datos:
#● Tipo de producto (alimento, limpieza, perfumería)
#● Cantidad de unidades vendidas (entre 1 y 20)
#● Precio unitario (mayor a 0)
#● Forma de pago (efectivo, tarjeta, transferencia)
#Se debe validar cada dato ingresado.
#Consideraciones:
#● Si la cantidad total de unidades vendidas supera las 200, se aplica un descuento
#del 10% sobre el total bruto.
#● Si supera las 400 unidades, el descuento será del 20%.
#● Las ventas pagadas en efectivo tienen un 5% de descuento adicional sobre el
#subtotal de esa venta.
#Se pide:
#1- Calcular el importe total bruto sin descuentos.
#2- Calcular el importe total final con todos los descuentos aplicados.
#3- Informar la venta más cara hecha con tarjeta.
#4- Calcular el promedio de precio unitario de todas la


ventas = 0
total_bruto = 0 
total_final = 0
venta_mas_cara_tarjeta = 0
suma_precios = 0
contador_efectivo = 0
contador_tarjeta = 0
contador_transferencia = 0

while ventas < 25:
    producto = input("ingrese tipo de producto (alimento, limpieza, perfumeria): ")
    while producto != "alimento" and producto != "limpieza" and producto != "perfumeria":
        producto = input("ERROR: ingrese un tipo de producto valido (alimento, limpieza, perfumeria): ")
    cantidad = int(input("ingrese cantidad comprada (minimo 1, maximo 20): "))
    while cantidad < 1 or cantidad > 20 :
        cantidad = int(input("ERROR: ingrese una cantidad valida (1-20): "))
    precio = float(input("ingrese precio unitario del producto: "))
    suma_precios += precio
    while precio <= 0 :
        precio = float(input("ERROR: ingrese un precio valido (mayor que cero): "))
    forma_pago = input("ingrese forma de pago (efetivo, tarjeta, transferencia): ")
    while forma_pago != "efetivo" and forma_pago != "tarjeta" and forma_pago != "transferencia":
        forma_pago = input("ERROR: ingrese una forma de pago valida (efetivo, tarjeta, transferencia): ")

    ventas += 1
    total_bruto = precio*cantidad

if cantidad > 400:
    descuento = total_bruto * 0.20
    total_final = total_bruto - descuento
elif cantidad > 200:
    descuento = total_bruto * 0.10
    total_final = total_bruto - descuento
else:
    total_final = total_bruto

if forma_pago == "efectivo":
    descuento = total_bruto * 0.5
    total_final = total_bruto - descuento

if forma_pago == "tarjeta" and total_final > venta_mas_cara_tarjeta:
    venta_mas_cara_tarjeta = total_final

promedio = suma_precios / ventas

if forma_pago == "efetivo":
    contador_efectivo +=1
elif forma_pago == "tarjeta":
    contador_tarjeta += 1
else:
    contador_transferencia += 1

if contador_efectivo > contador_tarjeta and contador_efectivo > contador_transferencia:
    mas_utilizada = "efectivo"
elif contador_tarjeta > contador_transferencia:
    mas_utilizada = "tarjeta"
else:
    mas_utilizada = "transferencia"

print(f"el importe total bruto sin descuentos es de: {total_bruto}")
print(f"el importe total final con todos los descuentos aplicados es de: {total_final}")
print(f"la venta más cara hecha con tarjeta fue de: {venta_mas_cara_tarjeta}")
print(f"el promedio de precio unitario de todas las ventas es de: {promedio}")
print(f"la forma de pago más utilizada fue: {mas_utilizada}")