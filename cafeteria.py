# ==============================
# CAFETERÍA ESCOLAR
# ==============================

# Diccionario con productos y precios
inventario = {
    "Mollete": 25.00,
    "Refresco": 18.50,
    "Papas": 15.00,
    "Torta": 35.00,
    "Agua": 12.00,
    "Galleta": 8.50
}

# Variable para guardar el total
total_venta = 0

# Ciclo principal del programa
while True:

    # Mostrar menú cada vez que termine una orden
    print("\n================================")
    print("      CAFETERÍA ESCOLAR")
    print("================================")
    print("Productos disponibles:\n")

    # Mostrar productos del inventario
    for producto in inventario.keys():
        print(f"{producto} -> ${inventario[producto]:.2f}")

    # Pedir producto
    producto = input(
        "\nEscribe el producto que deseas comprar "
        "(o escribe 'salir' para terminar): "
    ).title()

    # Salir del programa
    if producto == "Salir":
        break

    # Verificar si el producto existe
    precio = inventario.get(producto)

    if precio is None:
        print("⚠️ ERROR: Producto no encontrado")
        continue

    # Pedir cantidad
    try:
        cantidad = int(input(f"¿Cuántos/as {producto} quieres?: "))

        # Validar cantidad positiva
        if cantidad <= 0:
            print("⚠️ La cantidad debe ser mayor que 0")
            continue

    except ValueError:
        print("⚠️ Debes escribir un número entero")
        continue

    # Calcular subtotal
    subtotal = precio * cantidad
    total_venta += subtotal

    # Mostrar compra agregada
    print("\n✅ PRODUCTO AGREGADO")
    print(f"{cantidad} x {producto} = ${subtotal:.2f}")

    # Mostrar total acumulado
    print(f"🛒 Total acumulado: ${total_venta:.2f}")

# Mostrar total final
print("\n================================")
print(f"TOTAL A PAGAR: ${total_venta:.2f}")
print("¡Gracias por tu compra!")
print("================================")