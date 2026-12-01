# Trae una herramienta extra del programa que sirve para elegir cosas al azar
import random


# Crea una mini-herramienta que recibe una lista de palabras de cualquier tamaño
def elegir_palabra(*palabras):
    # Escoge una palabra al azar del grupo recibido, la pasa a minúsculas y la entrega como resultado
    return random.choice(palabras).lower()


# Crea una mini-herramienta para dibujar en pantalla las letras descubiertas y los espacios vacíos
def mostrar_tablero(palabra_secreta, letras_acertadas):
    # Prepara una libreta vacía donde se irán armando los espacios de la palabra
    tablero = []
    # Revisa una por una cada letra que forma la palabra secreta
    for letra in palabra_secreta:
        # Si esa letra ya fue adivinada por el jugador, la anota en la libreta
        if letra in letras_acertadas:
            tablero.append(letra)
        # Si todavía no la ha adivinado, pone un guion bajo para ocultarla
        else:
            tablero.append("_")
    # Junta todas las letras y guiones separados por un espacio y entrega el texto listo para mostrar
    return " ".join(tablero)


# Crea una mini-herramienta que pide una letra y se asegura de que sea válida
def pedir_letra(letras_usadas):
    # Repite la pregunta sin parar hasta que el jugador escriba algo permitido
    while True:
        # Pide una letra, borra espacios sobrantes a los lados y la convierte a minúscula
        letra = input("Elige una letra: ").strip().lower()
        # Revisa si escribió más de una letra o si puso números/símbolos en vez de una letra del abecedario
        if len(letra) != 1 or not letra.isalpha():
            # Muestra un aviso pidiendo que escriba únicamente una letra
            print("⚠️ Entrada inválida. Ingresa solo UNA letra del abecedario.")
        # Revisa si esa letra ya se encuentra en la lista de letras que dijo antes
        elif letra in letras_usadas:
            # Muestra un aviso recordándole que ya usó esa letra
            print(f"⚠️ Ya probaste la letra '{letra}'. Intenta con otra diferente.")
        # Si la letra pasó las dos revisiones anteriores, entra aquí
        else:
            # Entrega la letra válida para usarla en el juego y deja de preguntar
            return letra


# Crea la herramienta principal del juego que recibe varias palabras y opciones extra (como vidas o pistas)
def iniciar_ahorcado(*palabras, **configuracion):
    # Dibuja en pantalla el título decorado del juego y deja un renglón vacío
    print("=================================================\n          JUEGO DEL AHORCADO MODULAR 1.0\n=================================================\n")
    
    # Busca cuántas vidas se configuraron; si no se dijo nada, pone 6 vidas por defecto
    vidas = configuracion.get("vidas", 6)
    # Busca si se escribió una pista; si no hay ninguna, pone "Categoría general"
    pista = configuracion.get("pista", "Categoría general")
    
    # Usa la primera herramienta para elegir al azar la palabra secreta entre las recibidas
    palabra_secreta = elegir_palabra(*palabras)
    
    # Prepara una libreta vacía para anotar las letras correctas
    letras_acertadas = []
    # Prepara otra libreta vacía para anotar las letras equivocadas
    letras_incorrectas = []
    
    # Muestra en pantalla la pista para ayudar al jugador
    print(f"💡 Pista de la partida: {pista}")
    # Muestra en pantalla cuántas vidas tiene al empezar
    print(f"❤️ Tienes {vidas} vidas disponibles. ¡Comencemos!\n")
    
    # Mantiene el juego funcionando mientras al jugador le quede al menos 1 vida
    while vidas > 0:
        # Arma el dibujo actual de la palabra con las letras adivinadas hasta el momento
        estado_actual = mostrar_tablero(palabra_secreta, letras_acertadas)
        # Muestra en pantalla cómo va la palabra (con letras y guiones)
        print(f"Palabra:  {estado_actual}")
        # Muestra en pantalla las letras falladas y cuántas vidas le quedan
        print(f"Fallos:   {letras_incorrectas} | Vidas restantes: {vidas}")
        
        # Revisa si ya no queda ningún guion bajo ocultando letras (lo que significa que completó la palabra)
        if "_" not in estado_actual:
            # Felicita al jugador y le muestra la palabra completa en mayúsculas
            print(f"\n🎉 ¡VICTORIA! Descubriste la palabra secreta: '{palabra_secreta.upper()}'")
            # Termina el juego por completo porque ya ganó
            return
            
        # Pide una nueva letra enviando juntas las listas de aciertos y fallos para no repetir ninguna
        intento = pedir_letra(letras_acertadas + letras_incorrectas)
        
        # Revisa si la letra que eligió el jugador existe dentro de la palabra secreta
        if intento in palabra_secreta:
            # Guarda esa letra en la libreta de aciertos
            letras_acertadas.append(intento)
            # Muestra un mensaje felicitándolo por acertar la letra
            print(f"✅ ¡Bien hecho! La letra '{intento}' está en la palabra.\n")
        # Si la letra no está en la palabra secreta, entra aquí
        else:
            # Guarda esa letra en la libreta de fallos
            letras_incorrectas.append(intento)
            # Le quita 1 vida por haberse equivocado
            vidas -= 1
            # Muestra un mensaje avisando que falló
            print(f"❌ Fallaste. La letra '{intento}' no aparece.\n")
            
    # Si el juego termina porque se acabaron las vidas, muestra el mensaje de derrota y revela la palabra
    print(f"💀 ¡AHORCADO! Te quedaste sin vidas. La palabra secreta era: '{palabra_secreta.upper()}'")


# Arranca el juego entregándole 5 palabras posibles, 5 vidas y una pista sobre el tema
iniciar_ahorcado(
    "python", "algoritmo", "variable", "funcion", "diccionario",
    vidas=5,
    pista="Conceptos fundamentales de programación"
)