# Proyecto BUNNY-STATION - main.py

"""
Sistema de recomendación musical por consola BUNNY-STATION.

Programa principal que importa los modulos constantes, archivos,
pantalla y cuestionario para ejecutar el menu y las recomendaciones.
"""

import archivos
import pantalla
import cuestionario

# --------------- Programa Principal ---------------
pantalla.mostrar_banner()

lista_canciones, canciones_genero = archivos.cargar_canciones()

archivos.inicializar_historial()

opcion = ""

while opcion != "3":
    opcion = pantalla.menu_principal()

    if opcion == "1":
        nombre = input("Cual es tu nombre?: ")
        pantalla.saludar_usuario(nombre)

        if pantalla.inicio_usuario():
            continuar = "si"

            while continuar == "si":
                emocion, genero, total = cuestionario.hacer_preguntas()

                if total == 0:
                    continue

                print()
                print("============================================")
                print("              TUS RESULTADOS")
                print("============================================")
                print()
                print("PUNTOS OBTENIDOS:", total)

                pantalla.mostrar_canciones_genero(genero, canciones_genero)
                pantalla.mostrar_recomendaciones(total, lista_canciones)

                print()

                pantalla.mostrar_mensaje(total)
                archivos.guardar_historial(nombre, emocion, genero, total)

                continuar = input("quieres otra recomndación? (si/no): ")
                continuar = continuar.lower().strip()

            print()
            print("Regresando al menu principal...")

    elif opcion == "2":
        pantalla.consultar_historial()

    elif opcion == "3":
        pantalla.mostrar_despedida()

    else:
        print("respuesta no valida")
