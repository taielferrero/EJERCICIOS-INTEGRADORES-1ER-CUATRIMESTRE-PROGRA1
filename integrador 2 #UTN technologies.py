# UTN Technologies
# Actividades
# UTN Technologies, una reconocida software factory se encuentra en la búsqueda
# de ideas para su próximo desarrollo en Python, que promete revolucionar el
# mercado.
# Las posibles aplicaciones son las siguientes:
# ● Inteligencia artificial (IA),
# ● Realidad virtual/aumentada (RV/RA),
# ● Internet de las cosas (IOT)
# Para ello, la empresa realiza entre sus empleados una encuesta, con el
# propósito de conocer ciertas métricas.
# A) Los datos a ingresar por cada empleado encuestado son:
# ● nombre del empleado
# ● edad (no menor a 18)
# ● género (Masculino - Femenino - Otro)
# ● tecnologia (IA, RV/RA, IOT)
# B) Cargar por terminal 10 encuestas.
# C) Determinar:
# 1. Cantidad de empleados de género masculino que votaron por IOT o IA,
# cuya edad esté entre 25 y 50 años inclusive.
# 2. Porcentaje de empleados que no votaron por IA, siempre y cuando su
# género no sea Femenino o su edad se encuentre entre los 33 y 40.
# 3. Nombre y tecnología que votó, de los empleados de género masculino con
# mayor edad de ese género.

encuestas = 0
contador_m1 = 0
contador_m2 = 0
mayor_edad = 0
nombre_mayor = ""
tecnologia_mayor = ""

while encuestas < 10:
    nombre = input("ingrese su nombre: ")
    edad = int(input("ingrese su edad: "))
    while edad < 18 or edad > 100:
        edad = int(input("error. su edad es invalida. reingrese: "))
    genero = input("ingrese su genero(m/f/nb): ")
    while genero != "m" and genero != "f" and genero != "nb":
        genero = input("ingrese un genero valido (m/f/nb): ")
    tecnologia = input("ingrese su voto (IA, RV/RA, IOT):")
    while tecnologia != "IA" and tecnologia != "RV/RA" and tecnologia != "IOT":
        tecnologia = input("ingrese un voto valido (IA, RV/RA, IOT): ")
    
    

    if genero == "m" and (edad >=25 and edad <= 50) and (tecnologia == "IA" or tecnologia == "IOT"):
        contador_m1 += 1

    if genero == "m" and (edad <= 33 or edad >= 40) and (tecnologia == "RV/RA" or tecnologia == "IOT"):
        contador_m2 += 1


    if genero == "m":
        if edad > mayor_edad:
            mayor_edad = edad
            nombre_mayor = nombre
            tecnologia_mayor = tecnologia

    encuestas += 1

porcentaje = (contador_m2 / encuestas) * 100

        

print(f"Cantidad de empleados de género masculino que votaron por IOT o IA, cuya edad esté entre 25 y 50 años inclusive: {contador_m1}")
print(f"Porcentaje de empleados que no votaron por IA, siempre y cuando su género no sea Femenino o su edad se encuentre entre los 33 y 40: {porcentaje}%")
print(f"Nombre y tecnología que votaron los empleados de género masculino de mayor edad: {nombre_mayor}, {tecnologia_mayor}")