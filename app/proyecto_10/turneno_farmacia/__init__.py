Proyecto: Sistema de Turnos en Consola para Farmacia 🏥
¡Bienvenido! Hoy darás el salto hacia herramientas intermedias y avanzadas que distinguen a un desarrollador profesional en Python. Aprenderás a blindar tus programas contra fallos inesperados con manejo de errores (try, except, else, finally), a producir secuencias infinitas bajo demanda sin saturar la memoria usando generadores (yield), a envolver funciones para añadirles comportamiento automático mediante decoradores (@decorador) y a organizar tu código en paquetes y módulos reales.


El Escenario
Una cadena de farmacias necesita modernizar el dispensador de turnos de sus sucursales. El sistema debe generar números consecutivos independientes para tres áreas de atención (Perfumería, Farmacia y Cosmética), envolver cada ticket con un mensaje institucional estándar sin repetir código en cada función y proteger la interfaz de consola para que nunca se cierre si un cliente presiona una tecla equivocada o escribe texto en lugar de números.


Requisitos Técnicos del Programa


Estructura de Paquetes (__init__.py y módulos): Divide el proyecto en una carpeta paquete llamada turnero_farmacia/ que contenga:


__init__.py: Marca el directorio como un paquete importable de Python.


numeros.py: Contiene los generadores y el decorador de formato.


principal.py (en la raíz): Importa el paquete, gestiona el menú interactivo y captura excepciones.


Generadores (yield): Crea tres funciones generadoras (generar_perfumeria, generar_farmacia, generar_cosmetica) que produzcan turnos infinitos con prefijo (P-1, P-2...; F-1, F-2...; C-1, C-2...) usando yield y un bucle while True.


Decoradores (@decorar_ticket): Crea un decorador que reciba la función que obtiene el siguiente turno y la envuelva imprimiendo automáticamente antes y después del número el encabezado "Su turno es:" y el pie "Aguarde y será atendido".


Manejo de Errores (try, except, else, finally): Implementa bloques try-except para capturar errores de tipo (ValueError) cuando el usuario ingrese letras en vez de números, y valida opciones fuera de rango lanzando o controlando excepciones sin interrumpir la ejecución del dispensador.