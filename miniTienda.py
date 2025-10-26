# Lista que almacena todos los productos
productos = []           
# Id para los productos
siguiente_id = 1         

def generar_id():
    global siguiente_id
    id_producto = siguiente_id      
    siguiente_id += 1               
    return id_producto

#Crear nuevo producto y añadirlo a la lista "Productos"
def crear_producto():
    nombre_producto = input("Nombre del producto: ")
    precio_producto = float(input("Precio del producto: "))
    stock_producto = int(input("Stock disponible: "))
    
    producto = {
        "id": generar_id(),
        "nombre": nombre_producto,
        "precio": precio_producto,
        "stock": stock_producto,
        "estado": True
    }
    
    productos.append(producto)
    print("Producto creado correctamente.\n")
#Mostrar los productos
def listar_productos():
    if len(productos) == 0:
        print("No hay productos disponibles.\n")
    else:
        for producto in productos:
            print(producto)
        print()

#Buscar producto por id
def buscar_producto_por_id():
    id_buscar = int(input("ID del producto: "))
    for producto in productos:
        if producto["id"] == id_buscar:
            return producto
    return None

#Actualiar informacion del producto
def actualizar_producto():
    producto = buscar_producto_por_id()
    if producto is None:
        print("Producto no encontrado.\n")
    else:
        producto["nombre"] = input("Nuevo nombre: ")
        producto["precio"] = float(input("Nuevo precio: "))
        producto["stock"] = int(input("Nuevo stock: "))
        print("Producto actualizado correctamente.\n")

#Eliminar un producto de la lista productos
def eliminar_producto():
    producto = buscar_producto_por_id()
    if producto is None:
        print("Producto no encontrado.\n")
    else:
        productos.remove(producto)
        print("Producto eliminado correctamente.\n")

#estado del producto
def alternar_estado_producto():
    """Activa o inactiva un producto."""
    producto = buscar_producto_por_id()
    if producto is None:
        print("Producto no encontrado.\n")
    else:
        producto["activo"] = not producto["activo"]
        print("Estado del producto cambiado correctamente.\n")

#Creamos el menu de opciones
def menu_principal():
    while True:
        print("--- MENÚ PRINCIPAL ---")
        print("1. Crear producto")
        print("2. Listar productos")
        print("3. Buscar producto por ID")
        print("4. Actualizar producto")
        print("5. Eliminar producto")
        print("6. Activar/Inactivar producto")
        print("7. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            crear_producto()
        elif opcion == "2":
            listar_productos()
        elif opcion == "3":
            producto = buscar_producto_por_id()
            if producto:
                print(producto)
            else:
                print("Producto no encontrado.\n")
        elif opcion == "4":
            actualizar_producto()
        elif opcion == "5":
            eliminar_producto()
        elif opcion == "6":
            alternar_estado_producto()
        elif opcion == "7":
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida.\n")
menu_principal()

#-----------------------------EJERCICIO 2---------------------------------

#Lista vacía para guardar los usuarios
usuarios = []
siguiente_id_usuario = 1

#Funcion para generar un id al usuario
def generar_id_usuario():
    global siguiente_id_usuario
    id_usuario = siguiente_id_usuario
    siguiente_id_usuario += 1
    return id_usuario

#Funcion para crear un usuario 
def crear_usuario():
    nombre = input("Nombre del usuario: ")
    email = input("Email del usuario: ")
    usuario = {
        "id": generar_id_usuario(),
        "nombre": nombre,
        "email": email,
        "activo": True
    }
    usuarios.append(usuario)
    print("Usuario creado correctamente.\n")

#Funcion para leer la lista de usuarios
def listar_usuarios():
    if len(usuarios) == 0:
        print("No hay usuarios registrados.\n")
    else:
        for usuario in usuarios:
            print(usuario)
        print()

#Funcion para buscar a un usuario por su id 
def buscar_usuario_por_id():
    id_buscar = int(input("ID del usuario: "))
    for usuario in usuarios:
        if usuario["id"] == id_buscar:
            return usuario
    return None

#Funcion para actualizar la informacion de un usuario
def actualizar_usuario():
    usuario = buscar_usuario_por_id()
    if usuario is None:
        print("Usuario no encontrado.\n")
    else:
        usuario["nombre"] = input("Nuevo nombre: ")
        usuario["email"] = input("Nuevo email: ")
        print("Usuario actualizado correctamente.\n")

#Funcion para eliminar un usuario 
def eliminar_usuario():
    usuario = buscar_usuario_por_id()
    if usuario is None:
        print("Usuario no encontrado.\n")
    else:
        usuarios.remove(usuario)
        print("Usuario eliminado correctamente.\n")

#Funcion para el estado de un suario
def alternar_estado_usuario():
    usuario = buscar_usuario_por_id()
    if usuario is None:
        print("Usuario no encontrado.\n")
    else:
        usuario["activo"] = not usuario["activo"]
        print("Estado del usuario cambiado correctamente.\n")

#Funcion para el menu de opciones
def menu_usuarios():
    while True:
        print("--- MENÚ USUARIOS ---")
        print("1. Crear usuario")
        print("2. Listar usuarios")
        print("3. Buscar usuario por ID")
        print("4. Actualizar usuario")
        print("5. Eliminar usuario")
        print("6. Activar/Inactivar usuario")
        print("7. Volver al menú principal")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            crear_usuario()
        elif opcion == "2":
            listar_usuarios()
        elif opcion == "3":
            usuario = buscar_usuario_por_id()
            if usuario:
                print(usuario)
            else:
                print("Usuario no encontrado.\n")
        elif opcion == "4":
            actualizar_usuario()
        elif opcion == "5":
            eliminar_usuario()
        elif opcion == "6":
            alternar_estado_usuario()
        elif opcion == "7":
            break
        else:
            print("Opción no válida.\n")

#-----------------------------------EJERCICIO 3------------------
 # aquí se guardan los productos que el usuario quiere comprar
carrito = []     
# aquí se guardan las compras realizadas
ventas = []       
usuario_activo = None
siguiente_id_venta = 1

#Funcion para generar id a la venta
def generar_id_venta():
    global siguiente_id_venta
    id_venta = siguiente_id_venta
    siguiente_id_venta += 1
    return id_venta

#Funcion para saber que usuario esta comprando
def seleccionar_usuario():
    global usuario_activo
    id_usuario = int(input("ID del usuario: "))
    for usuario in usuarios:
        if usuario["id"] == id_usuario:
            usuario_activo = usuario
            print("Usuario seleccionado:", usuario["nombre"], "\n")
            return
    print("Usuario no encontrado.\n")

#Funcion para agregar productos al carrito
def agregar_al_carrito():
    if usuario_activo is None:
        print("Primero selecciona un usuario.\n")
        return
    id_producto = int(input("ID del producto: "))
    cantidad = int(input("Cantidad: "))
    for producto in productos:
        if producto["id"] == id_producto:
            carrito.append({
                "nombre": producto["nombre"],
                "precio": producto["precio"],
                "cantidad": cantidad
            })
            print("Producto añadido al carrito.\n")
            return
    print("Producto no encontrado.\n")

#Funcion para ver el carrito
def ver_carrito():
    if len(carrito) == 0:
        print("El carrito está vacío.\n")
        return
    total = 0
    print("--- CARRITO ---")
    for producto in carrito:
        subtotal = producto["precio"] * producto["cantidad"]
        print(producto["nombre"], "x", producto["cantidad"], "=", subtotal)
        total += subtotal
    print("Total:", total, "\n")

#Funcion para confirmar la compra
def confirmar_compra():
    global carrito
    if usuario_activo is None:
        print("Primero selecciona un usuario.\n")
        return
    if len(carrito) == 0:
        print("El carrito está vacío.\n")
        return
    total = 0
    for producto in carrito:
        total += producto["precio"] * producto["cantidad"]
    venta = {
        "id": generar_id_venta(),
        "usuario": usuario_activo["nombre"],
        "productos": carrito,
        "total": total
    }
    ventas.append(venta)
    carrito = []
    print("Compra confirmada. Total:", total, "\n")

#Funcion para ver el historial de ventas
def ver_ventas():
    if len(ventas) == 0:
        print("No hay ventas registradas.\n")
        return
    for venta in ventas:
        print("Venta ID:", venta["id"])
        print("Usuario:", venta["usuario"])
        print("Total:", venta["total"])
        print()

#Funcion para vaciar el carrito
def vaciar_carrito():
    global carrito
    carrito = []
    print("Carrito vaciado.\n")

#Menú de opciones
def menu_ventas():
    while True:
        print("--- MENÚ VENTAS ---")
        print("1. Seleccionar usuario")
        print("2. Agregar producto al carrito")
        print("3. Ver carrito")
        print("4. Confirmar compra")
        print("5. Ver ventas")
        print("6. Vaciar carrito")
        print("7. Volver")
        
        opcion = input("Elige una opción: ")
        
        if opcion == "1":
            seleccionar_usuario()
        elif opcion == "2":
            agregar_al_carrito()
        elif opcion == "3":
            ver_carrito()
        elif opcion == "4":
            confirmar_compra()
        elif opcion == "5":
            ver_ventas()
        elif opcion == "6":
            vaciar_carrito()
        elif opcion == "7":
            break
        else:
            print("Opción no válida.\n")

