# Proyecto BUNNY-STATION - pantalla.py

"""
Biblioteca pantalla: funciones que muestran en consola los menus,
saludos, canciones, recomendaciones y mensajes del sistema.
"""

import random
import archivos


def mostrar_banner():
    """
    (uso de funciones)
    no recibe nada
    muestra el encabezado principal de BUNNY-STATION
    no devuelve nada
    """
    print("====================================")
    print("          BUNNY-STATION")
    print("       TU MUSICA, TU MOMENTO")
    print("====================================")


def saludar_usuario(nombre):
    """
    (uso de funciones)
    recibe: nombre (string)
    muestra un mensaje de bienvenida personalizado para el usuario
    no devuelve nada
    """
    print("--------------------------------------------")
    print("hola", nombre, "!", "Bienvenid@ a BUNNY-STATION :)")
    print("--------------------------------------------")


def inicio_usuario():
    """
    (uso de condicionales, uso de funciones)
    no recibe nada
    confirma si el usuario desea iniciar la recomendacion musical
    devuelve: True si responde "si", False en otro caso (booleano)
    """
    print()
    print("               MENU PRINCIPAL")
    print("--------------------------------------------")
    inicio = input(
        "estas listo para encontrar tu musica de hoy? si, no: "
    )

    if inicio == "si":
        print("Okay! continuemos")
        return True
    elif inicio == "no":
        print("Gracias por usar BUNNY-STATION")
        return False
    else:
        print("respuesta no valida")
        return False


def menu_principal():
    """
    (uso de funciones)
    no recibe nada
    despliega las opciones principales y retorna la eleccion del usuario
    devuelve: opcion (string)
    """
    print()
    print("============================================")
    print("               MENU PRINCIPAL")
    print("============================================")
    print("1. Iniciar recomendacion musical")
    print("2. Consultar historial")
    print("3. Salir")
    print("--------------------------------------------")

    opcion = input("Selecciona una opcion: ")
    return opcion


def consultar_historial():
    """
    (uso de condicionales, uso de funciones)
    no recibe nada
    lee e imprime en consola el historial de recomendaciones guardadas
    no devuelve nada
    """
    contenido = archivos.leer_historial()

    print()
    print("--------------------------------------------")
    print("             HISTORIAL MUSICAL")
    print("--------------------------------------------")

    if contenido == "":
        print("Todavia no tienes recomendaciones guardadas.")
    else:
        print(contenido)


def mostrar_mensaje(total):
    """
    (uso de condicionales, uso de funciones)
    recibe: total (entero)
    imprime un mensaje motivacional segun el rango de puntos obtenidos
    no devuelve nada
    """
    if total >= 50 and total <= 70:
        print("¡Muy buena elección!")
    elif total >= 80 and total <= 100:
        print("¡Esta combinación se escucha bien!")
    elif total >= 110 and total <= 130:
        print("¡Hoy necesitas canciones muy intensas!")


def mostrar_canciones_genero(genero, canciones_genero):
    """
    (uso de biblioteca random, listas, ciclos, condicionales)
    recibe: genero (string), canciones_genero (lista)
    muestra las canciones disponibles filtradas por el genero elegido y
    elige una cancion sorpresa al azar con random.choice()
    no devuelve nada
    """
    print()
    print("--------------------------------------------")
    print("       CANCIONES SEGUN TU GENERO")
    print("--------------------------------------------")

    for fila in canciones_genero:
        if genero == fila[0]:
            for indice in range(1, len(fila)):
                print(indice, "-", fila[indice])
            cancion_sorpresa = random.choice(fila[1:])
            print("Cancion sorpresa:", cancion_sorpresa)


def mostrar_recomendaciones(total, lista_canciones):
    """
    (uso de diccionarios, condicionales, uso de funciones)
    recibe: total (entero), lista_canciones (diccionario)
    despliega las 5 recomendaciones asociadas al puntaje total obtenido
    no devuelve nada
    """
    print()
    print("--------------------------------------------")
    print("           TUS RECOMENDACIONES")
    print("--------------------------------------------")

    if total in lista_canciones:
        canciones = lista_canciones[total]
        print("1.", canciones[0])
        print("2.", canciones[1])
        print("3.", canciones[2])
        print("4.", canciones[3])
        print("5.", canciones[4])


def mostrar_despedida():
    """
    (uso de funciones)
    no recibe nada
    muestra el mensaje de despedida al salir del programa
    no devuelve nada
    """
    print()
    print("============================================")
    print("          GRACIAS POR USAR")
    print("             BUNNY-STATION")
    print("           ¡HASTA LA PROXIMA!")
    print("============================================")
