# EJERCICIOS INTEGRADORES

# Ejercicio 1: Registro de internaciones en un hospital
# Un hospital registra una cantidad indeterminada de internaciones en un día.
# Por cada paciente se ingresan los siguientes datos:
# ● Nombre del paciente
# ● Edad (entre 0 y 100)
# ● Tipo de atención (auto/camioneta/moto)
# ● Cantidad de días internado (entre 1 y 60)
# ● Costo por día (mayor a 0)
# ● Sexo (F, M, NB)
# ● Tiene obra social (sí/no)
# ● Forma de pago (efectivo, tarjeta, transferencia)
# Todos los datos deben ser validados.
# Consideraciones:
# ● Si el paciente tiene obra social, se aplica un descuento del 20% sobre el costo de su
# internación.
# ● Si la cantidad total de días acumulados supera los 500, se aplica un descuento
# general del 10% sobre el total bruto.
# Se pide:
# a. Total bruto recaudado por internaciones. Luego, total final con descuentos aplicados.
# b. Cantidad de pacientes por tipo de atención.
# c. El tipo de atención con mayor cantidad de días acumulados.
# d. El nombre del paciente con mayor costo total de internación.
# e. El promedio de costo por día de todos los pacientes.
# f. Qué forma de pago fue la más utilizada.
# g. Cuántos pacientes tienen más de 10 días de internación

# RESOLUCION:
# total_bruto = 0
# total_final = 0
# pacientes = 0
# paciente_mas_caro = 0
# urgencia = 0
# cirugia = 0
# control = 0
# dias_urgencia = 0
# dias_control = 0
# dias_cirugia = 0
# mayor_costo = 0
# nombre_mayor = ""
# cont_efe = 0
# cont_tarj = 0
# cont_transfe = 0

# seguir = "si"
# while seguir == "si":
    
#     nombre = input ("ingrese su nombre: ")
    
#     edad = int(input("ingrese su edad: "))
#     while edad < 0 or edad > 100:
#         edad = int(input("ERROR. su edad es invalida. reingrese: "))
    
#     tipo_internacion = input ("ingrese el tipo de internacion requerido (urgencia/control/cirugia):")
#     while tipo_internacion != "urgencia" and tipo_internacion != "control" and tipo_internacion != "cirugia":
#         tipo_internacion = input ("ERROR: ingrese un tipo de internacion valido (urgencia/control/cirugia): ")
    
#     dias_ingresado = int(input("ingrese la cantidad de dias ingresado: "))
#     while dias_ingresado < 1 or dias_ingresado > 100:
#         dias_ingresado = int(input("ERROR. la cantidad de dias es invalida. reingrese: "))
    
#     costo_x_dia = int(input("ingrese el costo por dia ingresado: "))
#     while costo_x_dia < 0:
#         costo_x_dia = int(input("ERROR. el costo ingresado es invalido. reingrese: "))
    
#     genero = input("ingrese su genero(m/f/nb): ")
#     while genero != "m" and genero != "f" and genero != "nb":
#         genero = input("ingrese un genero valido (m/f/nb): ")
    
#     obra_social = input("tiene obra social? (si/no): ")
#     while obra_social != "si" and obra_social != "no":
#         obra_social = input("ERROR. responda si o no: ")
    
#     forma_pago = input("ingrese forma de pago (efetivo, tarjeta, transferencia): ")
#     while forma_pago != "efetivo" and forma_pago != "tarjeta" and forma_pago != "transferencia":
#         forma_pago = input("ERROR: ingrese una forma de pago valida (efetivo, tarjeta, transferencia): ")

#     pacientes += 1

#     total_bruto = dias_alquiler*costo_x_dia

# seguir = input("seguir? (si/no): ")

# if obra_social == "si":
#     descuento = total_bruto * 0.20
#     total_final = total_bruto - descuento
# else:
#     total_final = total_bruto

# if dias_ingresado > 500:
#     descuento = total_bruto * 0.10
#     total_final = total_bruto - descuento
# else:
#     total_final = total_bruto

# if tipo_internacion == "urgencia":
#         urgencia += 1
#         dias_urgencia += dias_alquiler
# elif tipo_internacion == "cirugía":
#         cirugia += 1
#         dias_cirugia += dias_alquiler
# else:
#     control += 1
#     dias_control += dias_alquiler

# if dias_control > dias_cirugia and dias_control > dias_urgencia:
#     mayor_tipo = "control"
# elif dias_urgencia > dias_cirugia:
#     mayor_tipo = "urgencia"
# else:
#     mayor_tipo = "cirugia"

# if total_final > mayor_costo:
#     mayor_costo = total_final
#     nombre_mayor = nombre

# promedio = total_final / pacientes

# if forma_pago == "efectivo":
#         cont_efe += 1
# elif forma_pago == "tarjeta":
#         cont_tarj += 1
# else:
#     cont_transfe += 1

# if cont_efe > cont_tarj and cont_efe > cont_transfe:
#     forma_mas_usada = "efectivo"
# elif cont_tarj > cont_transfe:
#     forma_mas_usada = "tarjeta"
# else:
#     forma_mas_usada = "transfercia"

# if dias_alquiler > 10:
#     mas_de_diez +=1

# print(f"el importe total bruto recuadado sin descuentos es de: {total_bruto}")
# print(f"el importe total final recaudado con todos los descuentos aplicados es de: {total_final}")
# print(f"Cantidad de pacientes por tipo de atención: urgencia: {urgencia}. cirugia: {cirugia}. control {control}.")
# print(f"El tipo de atención con mayor cantidad de días acumulados fue: {mayor_tipo}")
# print(f"El nombre del paciente con mayor costo total de internación: {nombre_mayor} con un total de ${mayor_costo}")
# print(f"el promedio del costo por dia es de: {promedio}%")
# print(f"la forma de pago mas usada fue: {forma_mas_usada}")
# print(f"{mas_de_diez} pacientes estuvieron internados mas de diez dias.")

# -------------------------------------------------------------------------------------------------------------------------------------------------

# Ejercicio 2: Registro de alquiler de vehículos
# Una empresa registra alquileres de autos durante un período. No se sabe cuántos registros
# habrá.
# Por cada alquiler se ingresan:
# ● Nombre del cliente
# ● Tipo de vehículo (auto, camioneta, moto)
# ● Cantidad de días de alquiler (entre 1 y 30)
# ● Precio por día (mayor a 0)
# ● Kilómetros recorridos (entre 0 y 5000)
# ● Forma de pago (efectivo, tarjeta, transferencia)
# ● Cliente frecuente (sí/no)
# Validar todos los datos.
# Consideraciones:
# ● Si el cliente es frecuente, tiene un descuento del 15% sobre el total del alquiler.
# ● Si el total de kilómetros acumulados supera los 20000 km, se aplica un recargo del
# 10% sobre el total bruto general.
# ● Las camionetas tienen un recargo del 20% sobre su costo individual.
# Se pide:
# a. Calcular el importe total bruto y el total final.
# b. El tipo de vehículo con mayor cantidad de alquileres.
# c. El nombre del cliente que más días alquiló en total.
# d. El promedio de kilómetros recorridos.
# e. Qué tipo de vehículo acumuló más kilómetros.
# f. Cuántos alquileres fueron pagados con tarjeta.
# g. El alquiler de mayor importe (indicar cliente y monto)


# RESOLUCION:
# total_bruto = 0
# total_final = 0
# cont_auto = 0
# cont_chata = 0
# cont_moto = 0
# total_dias = 0
# mas_dias = 0
# nombre_mayor = ""
# mayor_costo = 0
# total_kilometros = 0
# km_moto = 0
# km_auto = 0
# km_chata = 0
# alquileres_tarjeta =0


# seguir = "si"
# while seguir == "si":
    
#     nombre = input ("ingrese su nombre: ")
    
#     tipo_vehiculo = input ("ingrese el tipo de vehiculo requerido (auto/camioneta/moto):")
#     while tipo_vehiculo != "auto" and tipo_vehiculo != "camioneta" and tipo_vehiculo != "moto":
#         tipo_vehiculo = input ("ERROR: ingrese un tipo de vehiculo valido (auto/camioneta/moto): ")
    
#     dias_alquiler = int(input("ingrese la cantidad de dias de alquiler (1-30): "))
#     while dias_alquiler < 1 or dias_alquiler > 30:
#         dias_alquiler = int(input("ERROR. la cantidad de dias es invalida. reingrese (1-30): "))
    
#     costo_x_dia = int(input("ingrese el costo por dia ingresado: "))
#     while costo_x_dia < 0:
#         costo_x_dia = int(input("ERROR. el costo ingresado es invalido. reingrese: "))
    
#     kilometros_recorridos = int(input("ingrese la cantidad de km recorridos (0-5000): "))
#     while kilometros_recorridos < 0 and kilometros_recorridos > 5000:
#         kilometros_recorridos = int(input("ERROR. reingrese la cantidad de km recorridos (0-5000): "))
    
#     forma_pago = input("ingrese forma de pago (efetivo, tarjeta, transferencia): ")
#     while forma_pago != "efetivo" and forma_pago != "tarjeta" and forma_pago != "transferencia":
#         forma_pago = input("ERROR: ingrese una forma de pago valida (efetivo, tarjeta, transferencia): ")
    
#     cliente_frecuente = input("es cliente frecuente? (si/no): ")
#     while cliente_frecuente != "si" and cliente_frecuente != "no":
#         cliente_frecuente = input("ERROR. responda si o no: ")
    
#     total_bruto = dias_alquiler * costo_x_dia

#     clientes += 1
#     total_dias += dias_alquiler
#     total_kilometros += kilometros_recorridos

# seguir = input("seguir? (si/no): ")

# if cliente_frecuente == "si":
#     descuento = total_bruto * 0.15
#     total_final = total_bruto - descuento

# if total_kilometros < 20000:
#     recargo = total_bruto * 0.10
#     total_final = total_bruto + recargo

# if tipo_vehiculo == "camioneta":
#     recargo = total_bruto * 0.20
#     total_final = total_bruto + recargo

# if tipo_vehiculo == "auto":
#     cont_auto += 1
#     km_auto += kilometros_recorridos
# elif tipo_vehiculo == "camioneta":
#     cont_chata += 1
#     km_chata += kilometros_recorridos
# else:
#     cont_moto +=1
#     km_moto += kilometros_recorridos

# if cont_chata > cont_auto and cont_chata > cont_moto:
#     mayor_alquiler = "camioneta"
# elif cont_auto > cont_moto:
#     mayor_alquiler = "auto"
# else:
#     mayor_alquiler = "moto"

# if total_dias > mas_dias:
#     mas_dias = total_dias
#     nombre_mayor = nombre

# promedio = total_kilometros / clientes

# if km_chata > km_auto and km_chata > km_moto:
#     mayor_km = "camioneta"
# elif km_auto > km_moto:
#     mayor_km = "auto"
# else:
#     mayor_km = "moto"

# if forma_pago == 'tarjeta':
#     alquileres_tarjeta += 1

# if total_final > mayor_costo:
#     mayor_costo = total_final
#     nombre_mayor = nombre


# print(f"el importe total bruto recuadado sin descuentos es de: {total_bruto}")
# print(f"el importe total final recaudado con todos los descuentos aplicados es de: {total_final}")
# print(f"El tipo de vehículo con mayor cantidad de alquileres es: {mayor_alquiler}")
# print(f"El nombre del cliente con mas cantidad de dias de alquiler es: {nombre_mayor}")
# print(f"el promedio de km recorridos por los clientes es: {promedio}%")
# print(f"el tipo de vehículo que acumuló más kilómetros fue: {mayor_km}")
# print(f"{alquileres_tarjeta} alquileres ueron pagados con tarjeta")
# print(f"El nombre del paciente con mayor costo total de internación: {nombre_mayor} con un total de ${mayor_costo}")

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Ejercicio 3: Registro de ventas en un gimnasio
# Un gimnasio registra ventas de planes a sus clientes. La cantidad de registros es
# indeterminada.
# Por cada venta se ingresan:
# ● Nombre del cliente
# ● Tipo de plan (mensual, trimestral, anual)
# ● Edad (entre 12 y 80)
# ● Precio del plan (mayor a 0)
# ● Forma de pago (efectivo, tarjeta, transferencia)
# ● Turno elegido (mañana, tarde, noche)
# ● Es alumno nuevo (sí/no)
# Validar todos los datos.
# Consideraciones:
# ● Si es alumno nuevo, tiene un descuento del 10%.
# ● Si se venden más de 50 planes en total, se aplica un descuento general del 5%.
# ● Los planes anuales tienen un recargo del 15%.
# Se pide:
# a. Total bruto y total final con descuentos/recargos.
# b. Cantidad de ventas por tipo de plan.
# c. El turno con más clientes.
# d. El nombre del cliente que pagó el plan más caro.
# e. El promedio de precios de planes vendidos.
# f. Qué forma de pago fue la más utilizada.
# g. Cuántos clientes son menores de 18 años

# RESOLUCION:

# alumnos = 0
# total_total = 0
# anual = 0
# trimestral = 0
# mensual = 0
# noche = 0
# tarde = 0
# mañana = 0
# cont_efe = 0
# cont_tarj = 0
# cont_transfe = 0
# menores = 0

# seguir = "si"
# while seguir == "si":
    
#     nombre = input ("ingrese su nombre: ")
    
#     tipo_plan = input ("ingrese el tipo de plan requerido (mensual, trimestral, anual):")
#     while tipo_plan != "mensual" and tipo_plan != "trimestral" and tipo_plan != "anual":
#         tipo_plan = input ("ERROR: ingrese un tipo de plan valido (mensual, trimestral, anual): ")

#     edad = int(input("ingrese su edad: "))
#     while edad < 12 or edad > 80:
#         edad = int(input("ERROR. su edad es invalida. reingrese: "))
    
#     precio_plan = int(input("ingrese el precio de su plan: "))
#     while precio_plan < 0:
#         precio_plan = int(input("ERROR. el precio ingresado es invalido. reingrese: "))
    
#     forma_pago = input("ingrese forma de pago (efetivo, tarjeta, transferencia): ")
#     while forma_pago != "efetivo" and forma_pago != "tarjeta" and forma_pago != "transferencia":
#         forma_pago = input("ERROR: ingrese una forma de pago valida (efetivo, tarjeta, transferencia): ")

#     turno = input("ingrese su tunro(mañana, tarde, noche): ")
#     while turno != "mañana" and turno != "tarde" and turno != "noche":
#         turno = input("ingrese un tuno valido (mañana, tarde, noche): ")
    
#     alumno_nuevo = input("es alumno nuevo? (si/no): ")
#     while alumno_nuevo != "si" and alumno_nuevo != "no":
#         alumno_nuevo = input("ERROR. responda si o no: ")

#     alumnos += 1
#     total_total += precio_plan

# seguir = input("seguir? (si/no): ")

# if alumno_nuevo == "si":
#     descuento = precio_plan * 0.10
#     total_final = precio_plan - descuento

# if tipo_plan == "anual":
#     recargo = precio_plan * 0.15
#     total_final = precio_plan - descuento

# if alumnos > 50: 
#     descuento = total_total * 0.05
#     total_final = total_total - descuento

# if tipo_plan == "anual":
#     anual += 1
# elif tipo_plan == "mensual":
#     mensual += 1
# else:
#     trimestral += 1

# if turno == "noche":
#     noche += 1
# elif turno == "tarde":
#     tarde += 1
# else:
#     mañana += 1

# if mañana > noche and mañana > tarde:
#     mayor_turno = "mañana"
# elif tarde > noche:
#     mayor_turno = "tarde"
# else:
#     mayor_turno = "noche"

# promedio = total_total / precio_plan

# if forma_pago == "efectivo":
#         cont_efe += 1
# elif forma_pago == "tarjeta":
#         cont_tarj += 1
# else:
#     cont_transfe += 1

# if cont_efe > cont_tarj and cont_efe > cont_transfe:
#     forma_mas_usada = "efectivo"
# elif cont_tarj > cont_transfe:
#     forma_mas_usada = "tarjeta"
# else:
#     forma_mas_usada = "transfercia"

# if edad > 12 and edad < 18:
#     menores += 1

# print(f"el importe total bruto recuadado sin descuentos es de: {total_total}")
# print(f"el importe total final recaudado con todos los descuentos aplicados es de: {total_final}")
# print(f"la cantidad de planes anuales vendidos es de: {anual}, la mensual: {mensual}, y la trimestral: {trimestral}")
# print(f"el turno con mas clientes es el turno: {mayor_turno}")
# print(f"el promedio de precios de planes vendidos es: {promedio}%")
# print(f"la forma de pago mas usada fue: {forma_mas_usada}")
# print(f"{menores} clientes son menores")

# -----------------------------------------------------------------------------------------------------------------------------------------------------