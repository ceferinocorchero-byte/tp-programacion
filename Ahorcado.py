import os
import random
import funciones_de_guardado

def limpiar_pantalla():
    os.system("cls" if os.name == "nt" else "clear") # limpia la consola según el sistema operativo

def jugar_ahorcado():
    limpiar_pantalla()
    # Creamos una lista con muchas palabras
    palabras = [
    "perro", "gato", "elefante", "jirafa", "leon", 
    "tigre", "mono", "oso", "pajaro", "pez", 
    "rana", "tortuga", "conejo", "caballo", "vaca",
    "manzana", "banana", "naranja", "uva", "pera", 
    "sandia", "fresa", "queso", "pan", "leche", 
    "helado", "galleta", "pastel", "jugo", "pizza",
    "pelota", "muneca", "carro", "tren", "avion", 
    "barco", "libro", "lapiz", "mesa", "silla", 
    "cama", "reloj", "mochila", "zapato", "sombrero",
    "sol", "luna", "estrella", "arbol", "flor"
    ]
    # Usamos la función random para que la maquina elige una palabra aleatoria
    palabra_secreta = random.choice(palabras).lower()
    
    letras_ingresadas = set()#Usamos set para que no se repitan las letras ingresadas
    vidas = 5
    puntos = 0
    
    print("\n--- INICIANDO NUEVA PARTIDA ---")
    
    while vidas > 0:
        # Usamos el bucle for para saber el estado de la palabra en cada letra ingresada
        estado_palabra = ""
        for letra in palabra_secreta:
            if letra in letras_ingresadas:
                estado_palabra += letra + " "
            else:
                estado_palabra += "_ "
                
        print("\nPalabra:", estado_palabra)
        print(f"Vidas restantes: {vidas}")
        
        # Verificamos si el jugador adivinó la palabra
        if "_" not in estado_palabra:
            print("\n¡Ganaste! La palabra era:", palabra_secreta)
            print(f"lo lograste con {puntos} puntos.")
            funciones_de_guardado.agregar_usuario("Ahorcado", puntos)
            funciones_de_guardado.mostrar_puntos("Ahorcado")
            limpiar_pantalla()
            return
            
                
        print("(Escribe '0' para volver al menú)")
        intento = input("Ingresa una letra: ").lower()
        
        if intento == '0':
            print("\nSaliendo al menú principal...")
            limpiar_pantalla()
            return 
        # Se verifica que se elija una letra y no otra cosa o varias letras
        if len(intento) != 1 or not intento.isalpha():
            input("Por favor, ingresa solo UNA letra válida.")
            limpiar_pantalla()
            continue
            
        if intento in letras_ingresadas:
            input("Ya intentaste con esa letra. ¡Prueba otra!")
            limpiar_pantalla()
            continue
            
        letras_ingresadas.add(intento)
        
        if intento in palabra_secreta:
            input("¡Muy bien! Esa letra está en la palabra.")
            limpiar_pantalla()
            puntos += 10
        else:
            vidas -= 1
            input("Esa letra no está. Pierdes una vida.")
            limpiar_pantalla()
            
    print("\n¡Perdiste! Te quedaste sin vidas.")
    print("La palabra secreta era:", palabra_secreta)


# ==========================================
# MENÚ PRINCIPAL
# ==========================================

def menu_principal():
    while True:
        print("\n========================================")
        print("      ¡BIENVENIDO AL AHORCADO!          ")
        print("========================================")
        print("1. Jugar nueva partida")
        print("2. Ver puntajes")
        print("3. Salir del programa")
        
        opcion = input("\nElige una opción (1/2/3): ")
        
        if opcion == '1':
            jugar_ahorcado()
        elif opcion == '2':
            limpiar_pantalla()
            # Aca mostramos los puntos
            funciones_de_guardado.mostrar_puntos("Ahorcado")
        elif opcion == '3':
            print("\n¡Gracias por jugar!")
            break 
        else:
            print("\n❌ Opción no válida. Por favor, ingresa 1, 2 o 3.")
