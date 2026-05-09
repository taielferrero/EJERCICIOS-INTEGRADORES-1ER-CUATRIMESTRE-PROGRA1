# Enunciado/s:
# Tabla de Posiciones de Torneo de Ping-Pong
# Cargar los datos de los jugadores con el propósito de realizar estadísticas (no se sabe cuántos):.
# Los datos que se cargarán son:
# Nombre del jugador
# Edad (validar)
# Cantidad de puntos (validar-número entero positivo, hasta 60).
# Número de partidos ganados (validar-número entero positivo, hasta 35).
# Tipo de saque ("plano", "liftado", "cortado")
# Categoría ("elite", "experto", "avanzado")
# Se necesita saber
# Tema A:
# 1-Cantidad de jugadores de la categoría "elite" con tipo de saque “plano”, cuya edad esté entre 19 y 25 años
# inclusive.
# 2-Nombre y Categoría del jugador de menor edad con más de 50 puntos.
# 3-Porcentaje de jugadores de categoría "experto".
# 4-Mostrar el promedio de edad de los jugadores cuya categoría es “avanzado”.
# 5-Determinar el tipo de saque más usado por los jugadores, cuya categoría sea “elite”.

jugadores_elite_plano = 0
menor_edad = 100
nombre_menor = ""
categoria_menor = ""
contador_avanzado = 0
total_edad_avanzado = 0

plano = 0
liftado = 0
cortado = 0

saque_mas_usado = ""

seguir = "si"
while seguir == "si":
    nombre = input ("ingrese su nombre: ")
    edad = int(input("ingrese su edad: "))
    while edad < 18 or edad > 100:
        edad = int(input("error. su edad es invalida. reingrese: "))
    puntos = int(input("ingrese sus puntos (max 60): "))
    while puntos < 0 or puntos > 60:
        puntos = int(input("ERROR: reingrese sus puntos (max 60):"))
    partidos_ganados = int(input("ingrese el numero de partidos ganados (max 35): "))
    while partidos_ganados < 0 or partidos_ganados > 60:
        partidos_ganados = int(input("ERROR: reingrese la cantidad de partidos ganados (max 35):"))
    tipo_saque = input ("ingrese su tipo de saque (plano/liftado/cortado): ")
    while tipo_saque != "plano" and tipo_saque != "liftado" and tipo_saque != "cortado":
        tipo_saque = input ("ERROR: ingrese un saque valido (plano/liftado/cortado): ")
    categoria = input ("ingrese su categoria (elite/experto/avanzado):")
    while categoria != "elite" and categoria != "experto" and categoria != "avanzado":
        categoria = input ("ERROR: ingrese una categoria valida (elite/experto/avanzado): ")
    
    if tipo_saque == "plano" and categoria == "elite" and (edad >= 19 and edad <= 25):
        jugadores_elite_plano += 1

    if puntos >= 50:
            if edad < menor_edad:
                menor_edad = edad
                nombre_menor = nombre
                categoria_menor = categoria

    if categoria == "avanzado":
        contador_avanzado += 1
        total_edad_avanzado += edad

        promedio = total_edad_avanzado / contador_avanzado

    if categoria == "elite":
        if tipo_saque == "cortado":
            cortado += 1
        elif tipo_saque == "liftado":
            liftado += 1
        elif tipo_saque == "plano":
            plano += 1

    if plano > liftado and plano > cortado:
        saque_mas_usado = "plano"
    elif liftado > plano and liftado > cortado:
        saque_mas_usado = "liftado"
    elif cortado > plano and cortado > liftado:
        saque_mas_usado = "cortado"
    else:
        saque_mas_usado = "empate entre 2 o mas tipos de saque"

seguir = input("seguir? (si/no): ")

print(f"Cantidad de jugadores de la categoría elite con tipo de saque plano, cuya edad esté entre 19 y 25 años inclusive: {jugadores_elite_plano}")
print(f"Nombre y Categoría del jugador de menor edad con más de 50 puntos: {nombre_menor}, {categoria_menor}")
print(f"Promedio de edad de los jugadores cuya categoría es avanzado: {promedio}")
print(f"Tipo de saque más usado por los jugadores, cuya categoría sea elite: {saque_mas_usado}")
