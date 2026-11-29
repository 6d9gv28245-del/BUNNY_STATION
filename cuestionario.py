# Proyecto BUNNY-STATION - cuestionario.py

"""
Biblioteca cuestionario: contiene la funcion que hace las 5 preguntas
al usuario y calcula el puntaje total obtenido.
"""


def hacer_preguntas():
    """
    (uso de condicionales, uso de funciones)
    no recibe nada
    realiza las 5 preguntas de personalizacion musical y calcula los
    puntos; si alguna respuesta no es valida retorna "", "", 0
    devuelve: emocion (string), genero (string), total (entero)
    """
    print()
    print("============================================")
    print("             PERSONALIZA TU MUSICA")
    print("============================================")
    print()

    emocion = input(
        "como te sientes el dia de hoy? (feliz, motivado, triste): "
    )
    emocion = emocion.lower().strip()

    if emocion == "feliz":
        puntos_emocion = 10
    elif emocion == "motivado":
        puntos_emocion = 20
    elif emocion == "triste":
        puntos_emocion = 30
    else:
        print("respuesta no valida")
        return "", "", 0

    print()

    genero = input(
        "que genero te gustaría escuchar hoy? (pop, trap, sadcore): "
    )
    genero = genero.lower().strip()

    if genero == "pop":
        puntos_genero = 10
    elif genero == "trap":
        puntos_genero = 20
    elif genero == "sadcore":
        puntos_genero = 30
    else:
        print("respuesta no valida")
        return "", "", 0

    print()

    actividad = input(
        "que estas haciendo? (tarea, limpiando, descansando): "
    )
    actividad = actividad.lower().strip()

    if actividad == "tarea":
        puntos_actividad = 10
    elif actividad == "limpiando":
        puntos_actividad = 20
    elif actividad == "descansando":
        puntos_actividad = 30
    else:
        print("respuesta no valida")
        return "", "", 0

    print()

    preferencia = input(
        "quieres escuchar una cancion para cantar o relajarte? "
        "(cantar, relajarme): "
    )
    preferencia = preferencia.lower().strip()

    if preferencia == "cantar":
        puntos_preferencia = 10
    elif preferencia == "relajarme":
        puntos_preferencia = 20
    else:
        print("respuesta no valida")
        return "", "", 0

    print()

    horario = input("es de dia o de noche? (dia, noche): ")
    horario = horario.lower().strip()

    if horario == "dia":
        puntos_horario = 10
    elif horario == "noche":
        puntos_horario = 20
    else:
        print("respuesta no valida")
        return "", "", 0

    total = (
        puntos_emocion
        + puntos_genero
        + puntos_actividad
        + puntos_preferencia
        + puntos_horario
    )

    return emocion, genero, total
