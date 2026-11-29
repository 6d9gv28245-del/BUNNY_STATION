BUNNY-STATION

Tu música, tu momento 🎵

Contexto

Muchas veces queremos escuchar música, pero no siempre sabemos qué canción va de acuerdo con nuestro estado de ánimo o con lo que estamos haciendo en ese momento. La música puede acompañarnos en diferentes situaciones, ya sea cuando estamos felices, motivados, tristes, realizando alguna actividad o simplemente queremos relajarnos.

BUNNY-STATION es un recomendador musical inspirado en Bad Bunny que busca ofrecer una experiencia personalizada de acuerdo con las preferencias y el estado de ánimo del usuario.

El programa realiza un cuestionario de cinco preguntas relacionadas con la emoción, el género musical, la actividad que está realizando el usuario, su preferencia entre cantar o relajarse y el horario del día. Cada respuesta tiene un valor de puntos que se suma para obtener un resultado final.

De acuerdo con la puntuación obtenida, el programa muestra cinco canciones recomendadas de Bad Bunny. También presenta canciones relacionadas con el género musical seleccionado y un mensaje que corresponde al resultado.

Además, BUNNY-STATION permite realizar diferentes recomendaciones durante una misma ejecución y consultar un historial con la información de las recomendaciones realizadas.

Instrucciones

Descargar la carpeta completa del proyecto, abrir una terminal dentro de ella y ejecutar:

python3 BUNNY-STATION.py

En algunas computadoras el comando puede ser python en lugar de python3.

Es importante mantener todos los archivos dentro de la misma carpeta para que el programa pueda encontrar los módulos y los archivos de texto que necesita.

Al iniciar el programa se muestra el menú principal, desde donde el usuario puede acceder a las diferentes funciones:

| Opción | Qué hace |
|---|---|
| 1. Iniciar recomendación | Comienza el cuestionario para personalizar la música. |
| 2. Consultar historial | Muestra las recomendaciones realizadas durante la sesión actual. |
| 3. Salir | Finaliza la ejecución del programa. |

Para realizar una recomendación, el programa solicita los siguientes datos:

| Pregunta | Opciones disponibles |
|---|---|
| ¿Cómo te sientes? | Feliz, motivado o triste |
| ¿Qué género te gustaría escuchar? | Pop, trap o sadcore |
| ¿Qué estás haciendo? | Tarea, limpiando o descansando |
| ¿Qué prefieres escuchar? | Cantar o relajarte |
| ¿Es de día o de noche? | Día o noche |

Cada respuesta obtiene una cantidad de puntos de acuerdo con la opción seleccionada. Al finalizar el cuestionario, se suman los valores para determinar las canciones recomendadas.

El programa también permite repetir el cuestionario y consultar el historial antes de salir.

**Importante:** El historial se guarda temporalmente durante la ejecución del programa. Al iniciar una nueva ejecución, el archivo `historial.txt` se limpia para comenzar una sesión nueva. Por esta razón, las recomendaciones anteriores no se conservan al cerrar y volver a abrir el programa.

## Estructura del proyecto

| Archivo | Contenido |
|---|---|
| `BUNNY-STATION.py` | Programa principal. Coordina el funcionamiento de los diferentes módulos y la ejecución del programa. |
| `archivos.py` | Contiene las funciones para inicializar, cargar, guardar y leer información de los archivos de texto. |
| `constantes.py` | Contiene las constantes compartidas que utiliza el proyecto, como los nombres de los archivos. |
| `cuestionario.py` | Contiene la lógica del cuestionario y la obtención de las respuestas y puntuaciones del usuario. |
| `pantalla.py` | Se encarga de mostrar los menús, mensajes y resultados en pantalla. |
| `canciones.txt` | Contiene el catálogo de canciones organizado por puntuaciones y géneros musicales. |
| `historial.txt` | Almacena temporalmente los datos de las recomendaciones realizadas durante la sesión. |

### Funciones del módulo archivos.py

| Función | Qué hace |
|---|---|
| `inicializar_historial()` | Abre el archivo `historial.txt` en modo escritura para borrar la información anterior al iniciar una nueva ejecución. |
| `cargar_canciones()` | Lee el catálogo de `canciones.txt`, organiza las canciones por puntuación y género y devuelve dos estructuras de datos. |
| `guardar_historial(nombre, emocion, genero, total)` | Registra el nombre, la emoción, el género y los puntos obtenidos por el usuario. |
| `leer_historial()` | Lee el contenido de `historial.txt` y lo devuelve para poder mostrarlo en pantalla. |

## Herramientas adicionales que usé

| Herramienta | Qué hace | Para qué la usé |
|---|---|---|
| `from` | Permite importar elementos específicos de otro archivo de Python. | Obtener funciones o constantes de otros módulos del proyecto. |
| `import` | Permite importar módulos de Python. | Utilizar herramientas de otros módulos. |
| `.strip()` | Elimina espacios y saltos de línea al inicio y al final de un texto. | Limpiar cada línea del archivo antes de procesar su información. |
| `.split()` | Separa un texto en diferentes partes utilizando un separador. | Dividir la información de las canciones para organizarla. |
| `\n` | Representa un salto de línea. | Separar los datos al guardar la información en el historial. |
| `continue` | Omite el resto de las instrucciones de una repetición y comienza la siguiente vuelta del ciclo. | Permitir que el programa continúe cuando se presenta una respuesta no válida. |
| `.lower()` | Convierte todas las letras de un texto a minúsculas. | Facilitar la comparación de las respuestas del usuario sin importar las mayúsculas. |
| `random.choice()` | Selecciona aleatoriamente un elemento de una lista. | Elegir canciones al momento de generar las recomendaciones. |

## Funcionamiento de las puntuaciones

El sistema utiliza cinco categorías para obtener una puntuación final. Cada respuesta tiene un valor asignado:

| Categoría | Respuesta | Puntos |
|---|---|---:|
| Emoción | Feliz | 10 |
| Emoción | Motivado | 20 |
| Emoción | Triste | 30 |
| Género | Pop | 10 |
| Género | Trap | 20 |
| Género | Sadcore | 30 |
| Actividad | Tarea | 10 |
| Actividad | Limpiando | 20 |
| Actividad | Descansando | 30 |
| Preferencia | Cantar | 10 |
| Preferencia | Relajarme | 20 |
| Horario | Día | 10 |
| Horario | Noche | 20 |

La puntuación final se obtiene sumando los puntos de las cinco respuestas.

El resultado puede ir desde 50 hasta 130 puntos, aumentando de 10 en 10. Cada puntuación corresponde a una lista de cinco canciones almacenada en `canciones.txt`.

## Herramientas utilizadas

- **Python:** Lenguaje de programación utilizado para desarrollar el proyecto.
- **Thonny:** Entorno de desarrollo utilizado para escribir, ejecutar y probar el código.
- **GitHub:** Plataforma utilizada para almacenar y organizar los archivos del proyecto.

El programa utiliza herramientas propias de Python y archivos de texto para almacenar la información. No requiere instalar bibliotecas externas.

## Objetivo del proyecto

BUNNY-STATION tiene como objetivo desarrollar un sistema de recomendaciones musicales que combine las preferencias del usuario con diferentes situaciones y estados de ánimo.

Durante su desarrollo se aplicaron conceptos de programación como funciones, parámetros, ciclos, condicionales, listas, diccionarios, módulos y manejo de archivos de texto.

El proyecto también busca demostrar la importancia de organizar el código en diferentes módulos, utilizar funciones reutilizables y trabajar con información almacenada en archivos externos.

## Referencias

random —Generar números pseudoaleatorios — documentación de Python - 3.9.25. (s. f.). https://docs.python.org/es/3.9/library/random.html

Input and output. (s. f.). Python Documentation. https://docs.python.org/es/3/tutorial/inputoutput.html

El sistema de importación. (s. f.). Python Documentation. https://docs.python.org/es/3/reference/import.html

Continue en Python. (s. f.). El Libro de Python. https://ellibrodepython.com/continue-python





