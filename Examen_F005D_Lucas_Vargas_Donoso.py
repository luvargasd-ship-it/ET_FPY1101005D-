def validar_titulo(titulo):
    return titulo.strip() != ""

def validar_plataforma(plataforma):
    return plataforma.strip() != ""

def validar_genero(genero):
    return genero.strip() != ""

def validar_editor(editor):
    return editor.strip() != ""

def validar_clasificacion(clasificacion):
    if clasificacion == "E" or clasificacion == "T" or clasificacion == "M":
        return True
    else:
        return False
    
def validar_multiplayer(multiplayer):
    if multiplayer.lower() == "s" or multiplayer.lower() == "n":
        return True
    else:
        return False

def validar_precio(precio):
    if precio > 0:
        return True
    else:
        return False
    
def validar_stock(stock):
    if stock >= 0:
        return True
    else:
        return False

def buscar_codigo(diccionario, codigo):
    return codigo.upper() in diccionario

def stock_por_plataforma(juegos, inventario, categoria):
    total_stock = 0
    for codigo, datos in juegos.items():
        if datos[1].lower() == categoria.lower():
            total_stock += inventario[codigo][1]
    print(f"El total de stock disponibles es: {total_stock}")

def busqueda_rango_precio(juegos, inventario, p_min, p_max):
    encontrados = []
    for codigo, datos in inventario.items():
        precio = datos[0]
        stock = datos[1]

        if p_min <= precio <= p_max and stock > 0:
            titulo = juegos[codigo][0]
            encontrados.append(f"{titulo}=={codigo}")
            
    if encontrados:
        encontrados.sort()
        print(f"Los juegos encontrados son: {encontrados}")
    else:
        print("No hay juegos en ese rango de precios.")

def actualizar_precio(inventario, codigo, nuevo_precio):
    codigo = codigo.upper()
    if buscar_codigo(inventario, codigo):
        inventario[codigo][0] = nuevo_precio
        return True
    return False

def agregar_juego(juegos, inventario, codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    codigo = codigo.upper()

    es_multiplayer = True if multiplayer.lower() == 's' else False

    juegos[codigo] = [titulo, plataforma, genero, clasificacion, es_multiplayer, editor]
    inventario[codigo] = [precio, stock]
    return True

def eliminar_juego(juegos, inventario, codigo):
    codigo = codigo.upper()
    if buscar_codigo(juegos, codigo):
        juegos[codigo].pop()
        inventario[codigo].pop()
        return True
    return False

def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("ERROR: Debe ingresar un número entero positivo")

def main():
    juegos = {
        'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
        'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
        'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
        'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
        'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
        'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
    }
    
    inventario = {
        'G001': [9990, 7],
        'G002': [19990, 0],
        'G003': [42990, 3],
        'G004': [14990, 5],
        'G005': [17990, 9],
        'G006': [39990, 2],
    }

    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            plataforma = input("Ingrese plataforma a consultar: ")
            stock_por_plataforma(juegos, inventario, plataforma)
            
        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        busqueda_rango_precio(juegos, inventario, p_min, p_max)
                        break
                    else:
                        print("Los valores deben ser positivos y el precio mínimo menor o igual al máximo.")
                except ValueError:
                    print("Debe ingresar valores enteros")
                    
        elif opcion == 3:
            while True:
                codigo = input("Ingrese código del juego: ")
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if validar_precio(nuevo_precio):
                        if actualizar_precio(inventario, codigo, nuevo_precio):
                            print("Precio actualizado")
                        else:
                            print("El código no existe")
                        
                        resp = input("¿Desea actualizar otro precio (s/n)?: ").lower()
                        if resp != 's':
                            break
                    else:
                        print("El precio debe ser mayor que cero.")
                except ValueError:
                    print("Debe ingresar un valor entero.")
                    
        elif opcion == 4:
            codigo = input("Ingrese código del juego: ")
            if not codigo.strip() or buscar_codigo(juegos, codigo):
                print("El código ya existe o está vacío.")
                continue
                
            titulo = input("Ingrese título: ")
            if not validar_titulo(titulo):
                continue
                
            plataforma = input("Ingrese plataforma: ")
            if not validar_plataforma(plataforma):
                continue
                
            genero = input("Ingrese género: ")
            if not validar_genero(genero):
                continue
                
            clasificacion = input("Ingrese clasificación: ")
            if not validar_clasificacion(clasificacion):
                continue
                
            multi = input("¿Es multiplayer? (s/n): ").lower()
            if not validar_multiplayer(multi):
                continue
                
            editor = input("Ingrese editor: ")
            if not validar_editor(editor):
                continue
                
            try:
                precio = int(input("Ingrese precio: "))
                if not validar_precio(precio):
                    continue
                    
                stock = int(input("Ingrese stock: "))
                if not validar_stock(stock):
                    continue
                    
                if agregar_juego(juegos, inventario, codigo, titulo, plataforma, genero, clasificacion, multi, editor, precio, stock):
                    print("Juego agregado")
            except ValueError:
                print("El precio y el stock deben ser números enteros.")
                
        elif opcion == 5:
            codigo = input("Ingrese código del juego: ")
            if eliminar_juego(juegos, inventario, codigo):
                print("Juego eliminado")
            else:
                print("El código no existe")
                
        elif opcion == 6:
            print("Programa finalizado.")
            break
main()   