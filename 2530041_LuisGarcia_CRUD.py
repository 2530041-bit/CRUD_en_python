# PORTADA

# Nombre: Luis Roberto Garcia Guillen
# Matrícula: 2530041
# Grupo: 1-3

# RESUMEN EJECUTIVO
"""
    Un CRUD permite Crear, Leer, Actualizar y Eliminar información.
    Este programa usa un diccionario para guardar productos en memoria.
    Se implementan funciones separadas para cada operación del CRUD.
    Incluye menú, validaciones y documentación solicitada en la actividad.
"""

# DESCRIPCIÓN DEL PROBLEMA
"""
    Se debe implementar un CRUD usando funciones y un menú para gestionar
    productos en memoria. Cada producto tiene: id, nombre, precio, cantidad.
"""

# Entradas: opción del menú, id, nombre, precio y cantidad
# Salidas: mensajes informativos de éxito o error

# Validaciones:
"""
    - Opciones válidas (0-5)
    - ID no vacío
    - Precio y cantidad numéricos y >= 0
"""

# Casos de prueba:
"""
    1) Normal: Crear → Leer → Actualizar → Eliminar
    2) Borde: precio = 0 y cantidad = 0 → válido
    3) Error: ID vacío, opción inválida o valor no numérico
"""

# ESTRUCTURA DE DATOS UTILIZADA
"""
    Diccionario donde la llave es el id y el valor otro diccionario:
    inventory[id] = {"name": ..., "price": ..., "quantity": ...}
    Se seleccionó por rapidez para buscar elementos existentes.
"""


# CRUD FUNCTIONS

def create_item(inventory, item_id, name, price, quantity):
    if item_id in inventory:
        print("Error: item already exists")
        return False
    inventory[item_id] = {
        "name": name,
        "price": price,
        "quantity": quantity
    }
    print("Item created successfully")
    return True


def read_item(inventory, item_id):
    if item_id not in inventory:
        print("Item not found")
        return None
    print(f"Item found: {inventory[item_id]}")
    return inventory[item_id]


def update_item(inventory, item_id, name, price, quantity):
    if item_id not in inventory:
        print("Item not found")
        return False
    inventory[item_id]["name"] = name
    inventory[item_id]["price"] = price
    inventory[item_id]["quantity"] = quantity
    print("Item updated successfully")
    return True


def delete_item(inventory, item_id):
    if item_id not in inventory:
        print("Item not found")
        return False
    del inventory[item_id]
    print("Item deleted successfully")
    return True


def list_items(inventory):
    if not inventory:
        print("No items in inventory")
        return
    print("\nItems in inventory:")
    for item_id, data in inventory.items():
        print(f"ID: {item_id} | Name: {data['name']} | Price: {data['price']} | Quantity: {data['quantity']}")


# INPUT VALIDATION FUNCTIONS

def non_empty_input(message):
    value = input(message).strip()
    if value == "":
        print("Error: empty input")
        return None
    return value


def positive_float_input(message):
    value = input(message).strip()
    try:
        number = float(value)
        if number < 0:
            raise ValueError
        return number
    except:
        print("Error: must be a positive number")
        return None


def positive_int_input(message):
    value = input(message).strip()
    try:
        number = int(value)
        if number < 0:
            raise ValueError
        return number
    except:
        print("Error: must be a positive integer")
        return None


# MAIN PROGRAM WITH MENU

def main():
    inventory = {}
    
    while True:
        print("\n===== MAIN MENU =====")
        print("1) Create item")
        print("2) Read item by ID")
        print("3) Update item by ID")
        print("4) Delete item by ID")
        print("5) List items")
        print("0) Exit")

        option = input("Select an option: ").strip()

        if option == "0":
            print("Exiting program...")
            break

        elif option == "1":
            item_id = non_empty_input("Enter item ID: ")
            if item_id is None: continue
            name = non_empty_input("Enter name: ")
            if name is None: continue
            price = positive_float_input("Enter price: ")
            if price is None: continue
            quantity = positive_int_input("Enter quantity: ")
            if quantity is None: continue
            create_item(inventory, item_id, name, price, quantity)

        elif option == "2":
            item_id = non_empty_input("Enter item ID: ")
            if item_id is None: continue
            read_item(inventory, item_id)

        elif option == "3":
            item_id = non_empty_input("Enter item ID: ")
            if item_id is None: continue
            name = non_empty_input("New name: ")
            if name is None: continue
            price = positive_float_input("New price: ")
            if price is None: continue
            quantity = positive_int_input("New quantity: ")
            if quantity is None: continue
            update_item(inventory, item_id, name, price, quantity)

        elif option == "4":
            item_id = non_empty_input("Enter item ID: ")
            if item_id is None: continue
            delete_item(inventory, item_id)

        elif option == "5":
            list_items(inventory)

        else:
            print("Error: invalid option")


if __name__ == "__main__":
    main()


# CONCLUSIONES
# El uso de funciones hace el código más claro y organizado.
# Los diccionarios permiten un acceso rápido a la información por ID.
# La validación de datos evita errores al usuario.
# Este CRUD puede crecer guardando información en archivos o bases de datos.

# REFERENCIAS
# 1) Tipos de datos y diccionarios python
# 2) Funciones de python
# 3) Ejercicios de CRUD en Python disponibles en línea
# 4) Videos de youtube
# 5) Apuntes en clase
