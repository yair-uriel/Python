# Trae una herramienta extra del programa que sirve para elegir cosas al azar
import random


# Muestra en la pantalla el título decorado del juego y deja un espacio vacío debajo
print("=================================================\n      ADIVINA EL NÚMERO SECRETO (0 - 100)\n=================================================\n")


# Pide al jugador que escriba su nombre y lo guarda
nombre_jugador = input("Ingresa tu nombre de jugador: ")


# Elige un número secreto al azar entre 0 y 100 y lo guarda en secreto
numero_secreto = random.randint(0, 100)


# Define que el jugador tendrá un límite de 8 oportunidades
intentos_maximos = 8


# Empieza un contador en 0 para llevar la cuenta de cuántas veces ha intentado
intentos_realizados = 0


# Crea una especie de interruptor apagado (Falso) para saber si ya ganó o todavía no
adivinado = False


# Prepara una libreta en blanco para ir anotando todos los números que diga el jugador
historial_intentos = []


# Saluda al jugador por su nombre y le explica las reglas del rango de números
print(f"\n¡Hola {nombre_jugador}! He pensado un número entre 0 y 100.")


# Le avisa cuántas oportunidades tiene en total y le desea suerte
print(f"Tienes exactamente {intentos_maximos} intentos para descubrirlo. ¡Suerte!\n")


# Empieza a repetir el juego una y otra vez mientras le queden oportunidades Y no haya adivinado
while intentos_realizados < intentos_maximos and not adivinado:
    # Calcula cuántas oportunidades le quedan restando las usadas al total
    intentos_restantes = intentos_maximos - intentos_realizados
    # Muestra en pantalla en qué turno va y cuántas vidas le quedan
    print(f"--- Turno {intentos_realizados + 1} de {intentos_maximos} (Te quedan {intentos_restantes}) ---")
    
    # Pide al jugador que escriba un número, se asegura de que sea un número entero y lo guarda
    estimacion = int(input("Escribe tu número: "))
    
    # Revisa qué pasó con el número que escribió el jugador para decidir qué hacer
    match estimacion:
        # Primera opción: si escribió un número menor que 0 o mayor que 100
        case _ if estimacion < 0 or estimacion > 100:
            # Le avisa que ese número no vale y que no perderá su turno
            print("⚠️ Número fuera de rango. Debe estar entre 0 y 100. Este turno no se descontará.\n")
            # Regresa directo al inicio del turno para pedirle otro número sin contar este error
            continue
            
        # Segunda opción: si el número escrito es exactamente igual al número secreto
        case _ if estimacion == numero_secreto:
            # Suma 1 al contador de intentos usados
            intentos_realizados += 1
            # Anota este número ganador en la libreta del historial
            historial_intentos.append(estimacion)
            # Enciende el interruptor de victoria (Verdadero) para que el juego se detenga
            adivinado = True
            # Felicita al jugador escribiendo su nombre en mayúsculas y le dice en cuántos turnos ganó
            print(f"\n🎉 ¡INCREÍBLE, {nombre_jugador.upper()}! Adivinaste el número {numero_secreto} en {intentos_realizados} intentos.")
            
        # Tercera opción: si el número escrito es más pequeño que el número secreto
        case _ if estimacion < numero_secreto:
            # Suma 1 al contador de intentos usados
            intentos_realizados += 1
            # Anota este número en la libreta del historial
            historial_intentos.append(estimacion)
            # Le da una pista diciéndole que busque un número más grande
            print("📈 Incorrecto. El número secreto es MAYOR.\n")
            
        # Cuarta opción: si no pasó nada de lo anterior (significa que el número es más grande que el secreto)
        case _:
            # Suma 1 al contador de intentos usados
            intentos_realizados += 1
            # Anota este número en la libreta del historial
            historial_intentos.append(estimacion)
            # Le da una pista diciéndole que busque un número más pequeño
            print("📉 Incorrecto. El número secreto es MENOR.\n")


# Cuando el juego termina, revisa si el interruptor de victoria sigue apagado (es decir, si perdió)
if not adivinado:
    # Muestra un mensaje avisando que se le acabaron las oportunidades
    print(f"\n💀 ¡GAME OVER! Se agotaron tus {intentos_maximos} intentos.")
    # Le revela cuál era el número secreto que nunca encontró
    print(f"El número secreto era: {numero_secreto}")


# Dibuja en pantalla el título de la sección donde se mostrará el resumen de la partida
print("\n=================================================\n            RESUMEN DE TUS INTENTOS\n=================================================")


# Revisa uno por uno todos los números anotados en la libreta, enumerándolos desde el 1
for turno, numero_probado in enumerate(historial_intentos, start=1):
    # Muestra en pantalla el número de turno y qué número intentó adivinar en esa ocasión
    print(f"   Intento #{turno}: probaste el {numero_probado}")