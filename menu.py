import math

def raiz_cuadrada():
    numero = float(input("Ingresa un número: "))
    print("La raíz cuadrada es:", math.sqrt(numero))

def exponente():
    base = float(input("Ingresa la base: "))
    exponente = float(input("Ingresa el exponente: "))
    print("El resultado es:", base ** exponente)

def compuerta_y():
    a = int(input("Ingresa el primer valor (0 o 1): "))
    b = int(input("Ingresa el segundo valor (0 o 1): "))
    print("Resultado AND (Y):", a and b)

def compuerta_o():
    a = int(input("Ingresa el primer valor (0 o 1): "))
    b = int(input("Ingresa el segundo valor (0 o 1): "))
    print("Resultado OR (O):", a or b)

while True:
    print("\n--- MENÚ ---")
    print("1. Raíz cuadrada")
    print("2. Exponente")
    print("3. Compuerta Y (AND)")
    print("4. Compuerta O (OR)")
    print("5. Salir")

    opcion = input("Escoge una opción: ")

    if opcion == "1":
        raiz_cuadrada()
    elif opcion == "2":
        exponente()
    elif opcion == "3":
        compuerta_y()
    elif opcion == "4":
        compuerta_o()
    elif opcion == "5":
        print("Programa terminado.")
        break
    else:
        print("Opción inválida.")