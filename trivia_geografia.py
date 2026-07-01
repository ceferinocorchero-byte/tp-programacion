# =====================================================================
# JUEGO: TRIVIA DE GEOGRAFÍA
# =====================================================================

# Lista de preguntas: Estructura de lista que contiene diccionarios para cada pregunta.
# Se puede expandir agregando nuevos diccionarios con el mismo formato.
PREGUNTAS_GEOGRAFIA = [
    {
        "pregunta": "¿Cuál es el río más largo del mundo?",
        "opciones": ["1- Río Nilo", "2- Río Amazonas", "3- Río Misisipi"],
        "correcta": 2
    },
    {
        "pregunta": "¿En qué continente se encuentra el desierto del Sahara?",
        "opciones": ["1- Asia", "2- África", "3- Oceanía"],
        "correcta": 2
    },
    {
        "pregunta": "¿Cuál es la capital de Italia?",
        "opciones": ["1- Roma", "2- Milán", "3- París"],
        "correcta": 1
    },
    {
        "pregunta": "¿Qué país tiene la mayor cantidad de habitantes en el mundo?",
        "opciones": ["1- India", "2- Estados Unidos", "3- China"],
        "correcta": 1
    }
]

def solicitar_opcion_valida():
    """
    Esta función le pide una opción al usuario y validar la entrada.
    Asegura que solo se devuelva un número entero entre 0 y 3.
    Utiliza excepciones (ValueError) y estructuras repetitivas para evitar errores.
    """
    opcion_elegida = -1  # Iniciamos en -1 para que entre al bucle while
    
    # Estructura repetitiva: itera hasta que la opción sea válida (0, 1, 2 o 3)
    while opcion_elegida < 0 or opcion_elegida > 3:
        try:
            # Aqui el usuario ingresa su respuesta
            entrada = input("Ingresa tu opción (1, 2, 3 o 0 para Salir): ")
            opcion_elegida = int(entrada)
            
            # Se valida si el numero esta dentro del rango adecuado
            if opcion_elegida < 0 or opcion_elegida > 3:
                print("-> Error: Por favor, elige un número del 0 al 3.")
                
        except ValueError:
            # Este codigo se activa si el usuario ingresa letras o simbolos
            print("-> Error: ¡Entrada inválida! Debes ingresar un número entero.")
            opcion_elegida = -1  # Reseteamos ante un error para que el bucle continue
            
    return opcion_elegida


def jugar_geografia():
    """
    Aqui se ejecuta el juego de Geografía y calcula el puntaje obtenido y lo retorna
    Permite interrumpir el juego en cualquier momento si el usuario ingresa 0.
    """
    print("\n=========================================")
    print("   BIENVENIDO A LA TRIVIA DE GEOGRAFÍA   ")
    print("=========================================")
    print("Responde las preguntas o ingresa 0 en cualquier momento para salir.\n")
    
    puntos_partida = 0
    
    # Ciclo for que recorre recorre cada pregunta de la lista de preguntas
    for item in PREGUNTAS_GEOGRAFIA:
        print(f"Pregunta: {item['pregunta']}")
        for opcion in item['opciones']:
            print(opcion)
        print("0- Volver al menú principal") # Mostramos la opción de salida en cada pregunta
            
        #Llamamos a la funcion que recibe y valida el input del ususario
        respuesta = solicitar_opcion_valida()
        
        # Si el usuario elige 0, se interrumpe la trivia, se muestran los puntos obtenidos y se vuelve al menu principal
        if respuesta == 0:
            print("\n-> Saliendo de la actividad... Volviendo al menú principal.")
            break # El break rompe el bucle for y salta al final
        
        # Verifica si la respuesta dada coincide con la "correcta"
        if respuesta == item['correcta']:
            print("¡Excelente! Respuesta CORRECTA. (+10 puntos)\n")
            puntos_partida += 10
        else:
            print(f"Incorrecto. La respuesta correcta era la opción {item['correcta']}.\n")
            
    print("========================================")
    print(f"Fin de la actividad. Puntos acumulados: {puntos_partida}")
    print("========================================")
    
    return puntos_partida # Retorna los puntos acumulados hasta el momento de salir del juego o de terminarlo


# Prueba del juego
jugar_geografia()