# Estructura FOR
# Actividades
# 1. Mostrar los números ascendentes desde el 1 al 10
# 2. Mostrar los números descendentes desde el 10 al 1
# 3. Ingresar un número. Mostrar los números desde 0 hasta el número
# ingresado.
# 4. Ingresar un número y mostrar la tabla de multiplicar de ese número. Por
# ejemplo si se ingresa el numero 5:
# 5 x 0 = 0
# 5 x 1 = 5
# 5 x 2 = 10
# 5 x 3 = 15 …
# 5. Se ingresan un máximo de 10 números o hasta que el usuario ingrese el
# número 0. Mostrar la suma y el promedio de todos los números.
# 6. Imprimir los números múltiplos de 3 entre el 1 y el 10 (*)
# 7. Mostrar los números pares que hay desde la unidad hasta el número 50 (*)
# 8. Realizar un programa que permita mostrar una pirámide de números. Por
# ejemplo: si se ingresa el numero 5, la salida del programa será la
# siguiente:
# 1
# 12
# 123
# 1234
# 12345
# 9. Ingresar un número. Mostrar todos los divisores que hay desde el 1 hasta
# el número ingresado. Mostrar la cantidad de divisores encontrados.
# 10.Ingresar un número. Determinar si el número es primo o no.
# 11.Ingresar un número. Mostrar cada número primo que hay entre el 1 y el
# número ingresado. Informar cuántos números primos se encontraron.

# 1
# for i in range (1, 11):
#     print(i)

#2
# for i in range (10, 0, -1):
#     print(i)

#3
# numero = int(input("ingrese un numero mayor que cero: "))

# for i in range (0, numero + 1):
#     print (i)

#4
# numero = int(input("ingrese un numero mayor que cero: "))

# for i in range (0, 11):
#     print (numero, "x", i, "=", numero*i)

#5
# suma = 0
# contador = 0

# for i in range (10):
#     numero = int(input("ingrese un numero mayor que cero (0 para terminar): "))

#     if numero == 0:
#         break

#     suma += numero
#     contador += 1

# if contador > 0:
#     promedio = suma/contador
#     print("la suma es:", suma)
#     print("el promedio es:", promedio)
# else:
#     print("no se ingresaron numeros.")

#6
# for i in range (1, 11):
#     if i % 3 == 0:
#         print (i)

#7
# for i in range (1, 50):
#     if i % 2 == 0:
#         print (i)

#8
# numero = int(input("Ingresá un número: "))

# for i in range(1, numero + 1):
#     for j in range(1, i + 1):
#         print(j, end="")
#     print()

#9
# contador = 0
# numero = int(input("Ingresá un número: "))

# for i in range(1, numero + 1):
#     if numero % i == 0:
#         print(i)
#         contador += 1

# print("Cantidad de divisores:", contador)

#10
# numero = int(input("Ingresá un número: "))
# contador = 0

# for i in range(1, numero + 1):
#     if numero % i == 0:
#         contador += 1

# if contador == 2:
#     print("Es primo")
# else:
#     print("No es primo")

#11
# numero = int(input("Ingresá un número: "))
# contador_primos = 0

# for i in range(1, numero + 1):
#     divisores = 0

#     for j in range(1, i + 1):
#         if i % j == 0:
#             divisores += 1

#     if divisores == 2:
#         print(i)
#         contador_primos += 1

# print("Cantidad de números primos:", contador_primos)