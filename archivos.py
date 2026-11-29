# Proyecto BUNNY-STATION - archivos.py

"""
Modulo archivos: carga el catalogo de canciones desde canciones.txt y
guarda o lee las recomendaciones en historial.txt.
"""

from constantes import ARCHIVO_CANCIONES, ARCHIVO_HISTORIAL


def inicializar_historial():
    """
    (uso de archivos de texto, uso de funciones)
    no recibe nada
    abre historial.txt en modo "w" para limpiarlo al iniciar el programa
    y lo cierra
    no devuelve nada
    """
    archivo = open(ARCHIVO_HISTORIAL, "w")
    archivo.close()


def cargar_canciones():
    """
    (uso de archivos de texto, diccionarios, listas, ciclo for)
    no recibe nada
    carga el catalogo de canciones por puntaje y genero desde el archivo
    devuelve: lista_canciones (diccionario), canciones_genero (lista)
    """
    lista_canciones = {}
    canciones_genero = []

    archivo = open(ARCHIVO_CANCIONES, "r")

    for linea in archivo:
        datos = linea.strip().split("|")

        if datos[0] == "pop" or datos[0] == "trap" or datos[0] == "sadcore":
            canciones_genero.append(datos)
        else:
            lista_canciones[int(datos[0])] = datos[1:]

    archivo.close()

    return lista_canciones, canciones_genero


def guardar_historial(nombre, emocion, genero, total):
    """
    (uso de archivos de texto, uso de funciones)
    recibe: nombre (string), emocion (string), genero (string),
    total (entero)
    registra los datos de la recomendacion actual en el archivo historial
    no devuelve nada
    """
    print()
    print("--------------------------------------------")
    print("          GUARDANDO HISTORIAL")
    print("--------------------------------------------")

    archivo = open(ARCHIVO_HISTORIAL, "a")

    archivo.write("Nombre: " + nombre + "\n")
    archivo.write("Emocion: " + emocion + "\n")
    archivo.write("Genero: " + genero + "\n")
    archivo.write("Puntos obtenidos: " + str(total) + "\n")
    archivo.write("----------------------\n")

    archivo.close()

    print("Informacion guardada correctamente")
    print()


def leer_historial():
    """
    (uso de archivos de texto, uso de funciones)
    no recibe nada
    lee y retorna el contenido guardado en el archivo historial
    devuelve: contenido (string)
    """
    archivo = open(ARCHIVO_HISTORIAL, "r")
    contenido = archivo.read()
    archivo.close()
    return contenido
