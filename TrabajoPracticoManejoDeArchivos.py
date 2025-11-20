# ==============================================================
# Practico Archivos - Gestion de Productos
# Programacion I - UTN a distancia
# ==============================================================

ARCHIVO = "productos.txt"

# ------------------------------------------------------------------
# 1. Crear archivo inicial (solo la primera vez)
# ------------------------------------------------------------------
def crear_archivo_inicial():
    datos_iniciales = [
        "Lapicera,120.5,30\n",
        "Cuaderno,850.0,15\n",
        "Goma,75.0,50\n"
    ]
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        f.writelines(datos_iniciales)
    print("Archivo productos.txt creado con datos iniciales.")

# ------------------------------------------------------------------
# 2. Leer y mostrar todos los productos
# ------------------------------------------------------------------
def mostrar_productos():
    print("\n=== LISTA DE PRODUCTOS ===")
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            for linea in f:
                linea = linea.strip()
                if linea:  # evita lineas vacias
                    nombre, precio, cantidad = linea.split(",")
                    print(f"Producto: {nombre} | Precio: ${float(precio):.2f} | Cantidad: {cantidad}")
    except FileNotFoundError:
        print("El archivo no existe todavia. Ejecuta la opcion 1 primero.")

# ------------------------------------------------------------------
# 3. Agregar un nuevo producto desde teclado (modo append)
# ------------------------------------------------------------------
def agregar_producto():
    print("\n--- Agregar nuevo producto ---")
    nombre = input("Nombre: ").strip()
    precio = input("Precio: ").strip()
    cantidad = input("Cantidad: ").strip()
    
    nuevo = f"{nombre},{precio},{cantidad}\n"
    
    with open(ARCHIVO, "a", encoding="utf-8") as f:
        f.write(nuevo)
    print(f"Producto '{nombre}' agregado correctamente.")

# ------------------------------------------------------------------
# 4. Cargar todos los productos en una lista de diccionarios
# ------------------------------------------------------------------
def cargar_productos_en_memoria():
    productos = []
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            for linea in f:
                linea = linea.strip()
                if linea:
                    nombre, precio, cantidad = linea.split(",")
                    productos.append({
                        "nombre": nombre,
                        "precio": float(precio),
                        "cantidad": int(cantidad)
                    })
    except FileNotFoundError:
        print("Archivo no encontrado.")
    return productos

# ------------------------------------------------------------------
# 5. Buscar producto por nombre
# ------------------------------------------------------------------
def buscar_producto():
    productos = cargar_productos_en_memoria()
    if not productos:
        return
    
    buscar = input("\nNombre del producto a buscar: ").strip().lower()
    encontrado = False
    
    for p in productos:
        if p["nombre"].lower() == buscar:
            print(f"\nProducto encontrado:")
            print(f"Nombre: {p['nombre']}")
            print(f"Precio: ${p['precio']:.2f}")
            print(f"Cantidad: {p['cantidad']}")
            encontrado = True
            break
    
    if not encontrado:
        print("Producto no encontrado.")

# ------------------------------------------------------------------
# 6. Guardar lista de diccionarios nuevamente en el archivo (sobrescribe)
# ------------------------------------------------------------------
def guardar_productos(productos):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        for p in productos:
            linea = f"{p['nombre']},{p['precio']},{p['cantidad']}\n"
            f.write(linea)
    print(f"\nArchivo actualizado con {len(productos)} productos.")

# ------------------------------------------------------------------
# Menu principal
# ------------------------------------------------------------------
def menu():
    while True:
        print("\n" + "="*50)
        print("     GESTION DE PRODUCTOS - ARCHIVOS")
        print("="*50)
        print("1. Crear archivo inicial (solo la primera vez)")
        print("2. Mostrar todos los productos")
        print("3. Agregar nuevo producto")
        print("4. Buscar producto por nombre")
        print("5. Guardar cambios y salir")
        print("6. Salir sin guardar")
        opcion = input("\nElige una opcion: ").strip()
        
        if opcion == "1":
            crear_archivo_inicial()
        elif opcion == "2":
            mostrar_productos()
        elif opcion == "3":
            agregar_producto()
            # Despues de agregar, se actualiza automaticamente en el archivo
        elif opcion == "4":
            buscar_producto()
        elif opcion == "5":
            productos = cargar_productos_en_memoria()
            guardar_productos(productos)
            print("Todo guardado correctamente")
            break
        elif opcion == "6":
            print("Saliendo sin guardar cambios en memoria.")
            break
        else:
            print("Opcion no valida.")

# ------------------------------------------------------------------
# Ejecutar programa
# ------------------------------------------------------------------
if __name__ == "__main__":
    menu()