# ============================================================
# servicios.py
# Contiene todas las funciones para manejar el inventario
# ============================================================

# Lista que almacena todos los productos del inventario
added_products = []

def mainMenu():
    """Muestra el menú de opciones y devuelve la opción elegida por el usuario."""
    print("\n=== MENÚ DE INVENTARIO ===")
    print("1) Agregar")
    print("2) Mostrar")
    print("3) Buscar")
    print("4) Actualizar")
    print("5) Eliminar")
    print("6) Estadísticas")
    print("7) Guardar CSV")
    print("8) Cargar CSV")
    print("9) Salir")

    # Validación de ingreso de número correcto
    while True:
        try:
            opcion = int(input("Ingrese la opción: "))
            return opcion  # Devuelve la opción elegida
        except ValueError:
            print("ERROR: Debe ingresar un número del 1 al 9.")

def add_product():
    """Agrega un producto al inventario con validación de precio y cantidad."""
    name = input("Nombre del producto: ")

    # Validación del precio
    while True:
        try:
            price = float(input(f"Precio de {name}: "))
            if price < 0:
                print("ERROR: El precio no puede ser negativo.")
                continue
            break
        except ValueError:
            print("ERROR: Precio inválido.")

    # Validación de la cantidad
    while True:
        try:
            quantity = int(input(f"Cantidad de {name}: "))
            if quantity < 0:
                print("ERROR: La cantidad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("ERROR: Cantidad inválida.")

    # Crear el producto como diccionario y agregar a la lista
    product = {'name': name, 'price': price, 'quantity': quantity}
    added_products.append(product)
    print(f"Producto '{name}' agregado correctamente.")

def show_inventory():
    """Muestra todos los productos registrados en el inventario."""
    if not added_products:  # Verifica si hay productos
        print("No hay productos registrados.")
        return

    print("\n=== INVENTARIO ===")
    for p in added_products:
        # Muestra el nombre, precio y cantidad de cada producto
        print(f"{p['name']} | Precio: {p['price']} | Cantidad: {p['quantity']}")

def search_product():
    """Busca un producto por su nombre y muestra sus datos."""
    name = input("Nombre del producto a buscar: ")
    for p in added_products:
        if p['name'].lower() == name.lower():  # Comparación sin importar mayúsculas/minúsculas
            print(f"Producto encontrado: {p['name']} | Precio: {p['price']} | Cantidad: {p['quantity']}")
            return
    print("ERROR: Producto no encontrado.")  # Si no se encuentra el producto

def update_product():
    """Actualiza precio y cantidad de un producto existente en el inventario."""
    name = input("Nombre del producto a actualizar: ")
    for p in added_products:
        if p['name'].lower() == name.lower():
            # Validación del nuevo precio
            while True:
                try:
                    new_price = float(input("Nuevo precio: "))
                    if new_price < 0:
                        print("ERROR: El precio no puede ser negativo.")
                        continue
                    break
                except ValueError:
                    print("ERROR: Precio inválido.")

            # Validación de la nueva cantidad
            while True:
                try:
                    new_quantity = int(input("Nueva cantidad: "))
                    if new_quantity < 0:
                        print("ERROR: La cantidad no puede ser negativa.")
                        continue
                    break
                except ValueError:
                    print("ERROR: Cantidad inválida.")

            # Actualizar los datos del producto
            p['price'] = new_price
            p['quantity'] = new_quantity
            print(f"Producto '{name}' actualizado correctamente.")
            return

    print("ERROR: Producto no encontrado.")  # Si no existe el producto

def delete_product():
    """Elimina un producto del inventario según su nombre."""
    name = input("Nombre del producto a eliminar: ")
    for p in added_products:
        if p['name'].lower() == name.lower():
            added_products.remove(p)  # Elimina el producto de la lista
            print(f"Producto '{name}' eliminado correctamente.")
            return
    print("ERROR: Producto no encontrado.")  # Si no se encuentra el producto

def inventory_stats():
    """Muestra estadísticas del inventario: cantidad total, valor total, producto más caro y con mayor stock."""
    if not added_products:
        print("No hay productos para mostrar estadísticas.")
        return

    # Calcula la cantidad total de productos
    total_quantity = sum(p['quantity'] for p in added_products)
    # Calcula el valor total del inventario (precio x cantidad)
    total_value = sum(p['price'] * p['quantity'] for p in added_products)
    # Encuentra el producto más caro
    most_expensive = max(added_products, key=lambda x: x['price'])
    # Encuentra el producto con mayor cantidad
    highest_stock = max(added_products, key=lambda x: x['quantity'])

    # Muestra las estadísticas en pantalla
    print("\n=== ESTADÍSTICAS DEL INVENTARIO ===")
    print(f"Cantidad total de productos: {total_quantity}")
    print(f"Valor total del inventario: {total_value:.2f}")
    print(f"Producto más caro: {most_expensive['name']} | Precio: {most_expensive['price']:.2f}")
    print(f"Producto con mayor stock: {highest_stock['name']} | Cantidad: {highest_stock['quantity']}")
