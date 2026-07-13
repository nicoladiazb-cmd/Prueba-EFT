
 
 
peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False],
}
 
cartelera = {
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3],
}
 
 
 
def cupos_genero(genero):
    
    total = 0
 
    genero = genero.lower()
 
    for codigo in peliculas.keys():
        genero_actual = peliculas[codigo][1]  # indice 1 = genero
 
        if genero_actual.lower() == genero:
            cupos = cartelera[codigo][1]  # indice 1 = cupos
            total = total + cupos
 
    print(f"El total de cupos disponibles es: {total}")
 
 
 
def busqueda_precio(p_min, p_max):
    
    resultados = []  # aqui vamos a ir guardando los "Titulo--Codigo"
 
    for codigo in cartelera.keys():
        precio = cartelera[codigo][0]  # indice 0 = precio
        cupos = cartelera[codigo][1]   # indice 1 = cupos
 
        if precio >= p_min and precio <= p_max and cupos != 0:
            titulo = peliculas[codigo][0]  # indice 0 = titulo
            texto = titulo + "--" + codigo
            resultados.append(texto)
 
    resultados.sort()
 
    if len(resultados) == 0:
        print("No hay películas en ese rango de precios.")
    else:
        print(f"Las películas encontradas son: {resultados}")
 
 
 
def actualizar_precio(codigo, nuevo_precio):
    codigo = codigo.upper()  # normalizamos para que no distinga mayus/minus
 
    if codigo in cartelera:
        cartelera[codigo][0] = nuevo_precio  # indice 0 = precio
        return True
    else:
        return False
 
 
 
def validar_codigo(codigo):
    if codigo.strip() == "":
        return False
    if codigo.upper() in peliculas:
        return False
    return True
 
 
def validar_titulo(titulo):
    return titulo.strip() != ""
 
 
def validar_genero(genero):
    return genero.strip() != ""
 
 
def validar_duracion(duracion):
    return duracion > 0
 
 
def validar_clasificacion(clasificacion):
    return clasificacion == 'A' or clasificacion == 'B' or clasificacion == 'C'
 
 
def validar_idioma(idioma):
    return idioma.strip() != ""
 
 
def validar_es3d(valor):
    return valor.lower() == 's' or valor.lower() == 'n'
 
 
def validar_precio(precio):
    return precio > 0
 
 
def validar_cupos(cupos):
    return cupos >= 0
 
 
def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion,
                      idioma, es_3d, precio, cupos):
    
    codigo = codigo.upper()
 
    if codigo in peliculas:
        return False
 
    peliculas[codigo] = [titulo, genero, duracion, clasificacion, idioma, es_3d]
    cartelera[codigo] = [precio, cupos]
    return True
 
 
 
def eliminar_pelicula(codigo):
    codigo = codigo.upper()
 
    if codigo in peliculas:
        del peliculas[codigo]
        del cartelera[codigo]
        return True
    else:
        return False
 
 
 
def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("=====================================")
 
 
def main():
    while True:
        mostrar_menu()
        opcion = input("Ingrese opción: ")
 
        if opcion == "1":
            genero = input("Ingrese género a consultar: ")
            cupos_genero(genero)
 
        elif opcion == "2":
            datos_validos = False
            while datos_validos == False:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    datos_validos = True
                except ValueError:
                    print("Debe ingresar valores enteros")
            busqueda_precio(p_min, p_max)
 
        elif opcion == "3":
            seguir = "s"
            while seguir == "s":
                codigo = input("Ingrese código de película: ")
                nuevo_precio = int(input("Ingrese nuevo precio: "))
 
                if actualizar_precio(codigo, nuevo_precio):
                    print("Precio actualizado")
                else:
                    print("El código no existe")
 
                seguir = input("¿Desea actualizar otro precio (s/n)?: ").lower()
 
        elif opcion == "4":
            codigo = input("Ingrese código de película: ")
            titulo = input("Ingrese título: ")
            genero = input("Ingrese género: ")
            duracion = int(input("Ingrese duración (minutos): "))
            clasificacion = input("Ingrese clasificación: ")
            idioma = input("Ingrese idioma: ")
            es3d_texto = input("¿Es 3D? (s/n): ")
            precio = int(input("Ingrese precio: "))
            cupos = int(input("Ingrese cupos: "))
 
            if not validar_codigo(codigo):
                print("Código inválido o ya existente")
            elif not validar_titulo(titulo):
                print("Título inválido")
            elif not validar_genero(genero):
                print("Género inválido")
            elif not validar_duracion(duracion):
                print("Duración inválida")
            elif not validar_clasificacion(clasificacion):
                print("Clasificación inválida")
            elif not validar_idioma(idioma):
                print("Idioma inválido")
            elif not validar_es3d(es3d_texto):
                print("Valor de 3D inválido")
            elif not validar_precio(precio):
                print("Precio inválido")
            elif not validar_cupos(cupos):
                print("Cupos inválidos")
            else:
                es_3d = (es3d_texto.lower() == 's')
                agregado = agregar_pelicula(codigo, titulo, genero, duracion,
                                             clasificacion, idioma, es_3d,
                                             precio, cupos)
                if agregado:
                    print("Película agregada")
                else:
                    print("El código ya existe")
 
        elif opcion == "5":
            codigo = input("Ingrese código de película: ")
            if eliminar_pelicula(codigo):
                print("Película eliminada")
            else:
                print("El código no existe")
 
        elif opcion == "6":
            print("Programa finalizado.")
            break  # rompe el while True y termina el programa
 
        else:
            print("Debe seleccionar una opción válida")
 
 
if __name__ == "__main__":
    main()