# Traemos una herramienta llamada 'Path' que sirve para crear, buscar y manejar carpetas y archivos en el computador
from pathlib import Path


# Definimos la dirección de nuestra carpeta principal llamada "Recetas", ubicada en el mismo lugar donde abrimos este programa
RUTA_BASE = Path.cwd() / "Recetas"


# Creamos una tarea encargada de preparar las carpetas y una receta inicial por si es la primera vez que usamos el programa
def inicializar_recetario():
    # Hacemos una lista con los nombres de las 3 carpetas básicas que queremos tener
    categorias_iniciales = ["Carnes", "Ensaladas", "Postres"]
    # Revisamos uno por uno los nombres de esa lista
    for categoria in categorias_iniciales:
        # Creamos cada carpeta dentro de "Recetas" (si ya existen, no pasa nada ni da error)
        (RUTA_BASE / categoria).mkdir(parents=True, exist_ok=True)
        
    # Definimos la dirección donde debería estar un archivo de texto de ejemplo dentro de la carpeta "Postres"
    receta_ejemplo = RUTA_BASE / "Postres" / "Brownie_Clasico.txt"
    # Preguntamos si ese archivo de ejemplo todavía NO existe en el computador
    if not receta_ejemplo.exists():
        # Si no existe, creamos el archivo y escribimos dentro los ingredientes y la preparación
        receta_ejemplo.write_text(
            # Primer renglón que se guardará dentro del archivo
            "Ingredientes: Chocolate amargo, mantequilla, huevos, azúcar y harina.\n"
            # Segundo renglón que se guardará dentro del archivo
            "Preparación: Fundir el chocolate, mezclar todo y hornear 25 minutos a 180°C.",
            # Nos aseguramos de que acepte tildes, la letra ñ y símbolos especiales como °
            encoding="utf-8"
        )


# Creamos una tarea pequeña que cuenta cuántas recetas tenemos guardadas en total
def contar_recetas_totales():
    # Busca todos los archivos de texto (.txt) en todas las subcarpetas y devuelve la cantidad total encontrada
    return len(list(RUTA_BASE.rglob("*.txt")))


# Creamos una tarea para mostrarle las carpetas disponibles al usuario y dejar que elija una
def elegir_categoria():
    # Revisa todo lo que hay dentro de "Recetas" y guarda en una lista únicamente lo que sean carpetas
    categorias = [carpeta for carpeta in RUTA_BASE.iterdir() if carpeta.is_dir()]
    
    # Preguntamos si la lista de carpetas quedó vacía
    if not categorias:
        # Si no hay ninguna carpeta, avisamos en pantalla
        print("⚠️ No hay categorías creadas todavía.")
        # Terminamos esta tarea devolviendo "nada"
        return None
        
    # Mostramos un título en pantalla
    print("\nCategorías disponibles:")
    # Recorremos las carpetas enumerándolas desde el 1 (1, 2, 3...)
    for indice, carpeta in enumerate(categorias, start=1):
        # Mostramos el número entre corchetes y únicamente el nombre corto de la carpeta (ej. "Postres")
        print(f"  [{indice}] {carpeta.name}")
        
    # Pedimos al usuario que escriba un número y le restamos 1 (porque el computador empieza a contar desde 0)
    opcion = int(input("Selecciona el número de la categoría: ")) - 1
    # Verificamos que el número elegido exista dentro del rango de carpetas disponibles
    if 0 <= opcion < len(categorias):
        # Si es válido, entregamos la carpeta elegida para usarla más adelante
        return categorias[opcion]
    # Si escribió un número que no existe, mostramos este aviso
    print("⚠️ Opción de categoría inválida.")
    # Terminamos devolviendo "nada"
    return None


# Creamos una tarea para mostrar las recetas dentro de una carpeta elegida y dejar que el usuario escoja una
def elegir_receta(ruta_categoria):
    # Busca todos los archivos de texto (.txt) dentro de esa carpeta y los guarda en una lista
    recetas = list(ruta_categoria.glob("*.txt"))
    
    # Preguntamos si esa carpeta no tiene ningún archivo de receta adentro
    if not recetas:
        # Si está vacía, mostramos este aviso en pantalla
        print("⚠️ Esta categoría aún no tiene recetas guardadas.")
        # Terminamos devolviendo "nada"
        return None
        
    # Mostramos un título indicando el nombre de la carpeta que estamos mirando
    print(f"\nRecetas en '{ruta_categoria.name}':")
    # Recorremos los archivos de recetas enumerándolos desde el 1
    for indice, archivo in enumerate(recetas, start=1):
        # Mostramos el número y el nombre del archivo quitándole la terminación ".txt" para que se vea limpio
        print(f"  [{indice}] {archivo.stem}")
        
    # Pedimos al usuario que elija el número de la receta y le restamos 1 para ajustarlo al conteo del computador
    opcion = int(input("Selecciona el número de la receta: ")) - 1
    # Verificamos que el número elegido corresponda a una receta real de la lista
    if 0 <= opcion < len(recetas):
        # Si es válido, entregamos el archivo de la receta elegida
        return recetas[opcion]
    # Si escribió un número fuera de rango, mostramos este aviso
    print("⚠️ Opción de receta inválida.")
    # Terminamos devolviendo "nada"
    return None


# Tarea para abrir una receta guardada y mostrar lo que dice por dentro
def leer_receta():
    # Pedimos al usuario que elija primero una categoría
    categoria = elegir_categoria()
    # Si eligió una categoría válida...
    if categoria:
        # Le pedimos que elija una receta dentro de esa categoría
        receta = elegir_receta(categoria)
        # Si eligió una receta válida...
        if receta:
            # Imprimimos un encabezado con el nombre de la receta en letras MAYÚSCULAS
            print(f"\n--- 📖 {receta.stem.upper()} ---")
            # Abrimos el archivo, leemos todo el texto que tiene guardado y lo guardamos en una caja llamada 'contenido'
            contenido = receta.read_text(encoding="utf-8")
            # Mostramos todo el texto de la receta en pantalla
            print(contenido)
            # Imprimimos una línea de 35 guiones para cerrar la lectura
            print("-" * 35)


# Tarea para inventar y guardar una receta nueva en el computador
def crear_receta():
    # Pedimos al usuario que elija en qué categoría quiere guardar su receta
    categoria = elegir_categoria()
    # Si eligió una categoría válida...
    if categoria:
        # Pedimos el nombre de la receta, quitamos espacios sobrantes a los lados y cambiamos los espacios del medio por guiones bajos
        nombre = input("Escribe el nombre de la nueva receta: ").strip().replace(" ", "_")
        # Pedimos al usuario que escriba los ingredientes y los pasos
        contenido = input("Escribe los ingredientes y preparación:\n> ")
        
        # Armamos la dirección completa del nuevo archivo combinando la carpeta elegida, el nombre y la terminación ".txt"
        nueva_ruta = categoria / f"{nombre}.txt"
        
        # Creamos el archivo en el computador y guardamos dentro todo el texto que escribió el usuario
        nueva_ruta.write_text(contenido, encoding="utf-8")
        # Mostramos un mensaje confirmando que la receta quedó guardada con éxito
        print(f"✅ Receta '{nombre}' guardada exitosamente en '{categoria.name}'.")


# Tarea para añadir una nota extra al final de una receta que ya existe sin borrar lo anterior
def actualizar_receta():
    # Pedimos al usuario que elija la categoría donde está la receta
    categoria = elegir_categoria()
    # Si eligió una categoría válida...
    if categoria:
        # Le pedimos que elija cuál receta quiere modificar
        receta = elegir_receta(categoria)
        # Si eligió una receta válida...
        if receta:
            # Pedimos que escriba la nota o consejo adicional que desea agregar
            nota_extra = input("Escribe la nota o paso adicional que deseas agregar:\n> ")
            # Abrimos el archivo en modo "agregar al final" (la letra "a") para no borrar lo que ya estaba escrito
            with open(receta, mode="a", encoding="utf-8") as archivo:
                # Escribimos un renglón nuevo al final del documento con la nota que ingresó el usuario
                archivo.write(f"\n[Nota agregada]: {nota_extra}")
            # Confirmamos en pantalla que la receta fue actualizada
            print(f"✅ La receta '{receta.stem}' ha sido actualizada.")


# Tarea para borrar definitivamente una receta del computador
def eliminar_receta():
    # Pedimos al usuario que elija la categoría donde está la receta a borrar
    categoria = elegir_categoria()
    # Si eligió una categoría válida...
    if categoria:
        # Le pedimos que elija la receta específica que quiere eliminar
        receta = elegir_receta(categoria)
        # Si eligió una receta válida...
        if receta:
            # Borramos el archivo directamente del disco duro del computador
            receta.unlink()
            # Avisamos en pantalla que la receta fue eliminada
            print(f"🗑️ La receta '{receta.stem}' ha sido eliminada.")


# Tarea extra para crear una carpeta nueva donde organizar más recetas
def crear_categoria():
    # Pedimos el nombre de la nueva carpeta, quitamos espacios a los lados y cambiamos espacios internos por guiones bajos
    nombre_cat = input("Nombre de la nueva categoría: ").strip().replace(" ", "_")
    # Armamos la dirección que tendrá esa nueva carpeta dentro de "Recetas"
    nueva_carpeta = RUTA_BASE / nombre_cat
    # Creamos la carpeta en el computador (si ya existía una con ese nombre, no da error)
    nueva_carpeta.mkdir(exist_ok=True)
    # Avisamos que la nueva categoría ya está lista para usarse
    print(f"📁 Categoría '{nombre_cat}' lista para usar.")


# Gran tarea principal que controla todo el menú y la interacción con el usuario
def ejecutar_menu():
    # Primero ejecutamos la tarea inicial para asegurarnos de que existan las carpetas y la receta de muestra
    inicializar_recetario()
    
    # Iniciamos un ciclo infinito para repetir el menú una y otra vez hasta que el usuario elija salir
    while True:
        # Imprimimos una línea decorativa leaving un espacio arriba
        print("\n=================================================")
        # Imprimimos el título principal del programa
        print("         RECETARIO DIGITAL PYTHON (CRUD)")
        # Imprimimos otra línea decorativa
        print("=================================================")
        # Mostramos en qué lugar exacto del computador están guardadas las carpetas
        print(f"📂 Ubicación: {RUTA_BASE}")
        # Contamos y mostramos cuántas recetas hay guardadas en este momento
        print(f"📊 Total de recetas almacenadas: {contar_recetas_totales()}\n")
        # Mostramos la opción 1 del menú
        print("[1] Leer una receta")
        # Mostramos la opción 2 del menú
        print("[2] Crear nueva receta")
        # Mostramos la opción 3 del menú
        print("[3] Actualizar receta existente (añadir nota)")
        # Mostramos la opción 4 del menú
        print("[4] Eliminar una receta")
        # Mostramos la opción 5 del menú
        print("[5] Crear nueva categoría")
        # Mostramos la opción 6 del menú
        print("[6] Salir del programa")
        
        # Esperamos a que el usuario escriba un número del 1 al 6 y limpiamos espacios sobrantes
        eleccion = input("\nElige una opción (1-6): ").strip()
        
        # Revisamos qué número escribió el usuario para ejecutar la tarea correspondiente
        match eleccion:
            # Si escribió "1":
            case "1":
                # Ejecutamos la tarea de leer una receta
                leer_receta()
            # Si escribió "2":
            case "2":
                # Ejecutamos la tarea de crear una receta nueva
                crear_receta()
            # Si escribió "3":
            case "3":
                # Ejecutamos la tarea de añadir una nota a una receta
                actualizar_receta()
            # Si escribió "4":
            case "4":
                # Ejecutamos la tarea de borrar una receta
                eliminar_receta()
            # Si escribió "5":
            case "5":
                # Ejecutamos la tarea de crear una carpeta nueva
                crear_categoria()
            # Si escribió "6":
            case "6":
                # Nos despedimos del usuario recordándole que sus archivos quedaron guardados
                print("👋 ¡Hasta luego! Tus recetas quedaron guardadas en el disco.")
                # Rompemos el ciclo infinito para cerrar el programa
                break
            # Si escribió cualquier otra cosa que no sea del 1 al 6:
            case _:
                # Mostramos un mensaje de advertencia y el menú volverá a aparecer
                print("⚠️ Opción no válida. Ingresa un número del 1 al 6.")


# Verificamos si estamos abriendo este archivo directamente como programa principal
if __name__ == "__main__":
    # Si es así, encendemos el motor y arrancamos el menú del recetario
    ejecutar_menu()

Proyecto: Sistema Universitario de Inscripción de Materias (POO) 🎓
¡Bienvenido! Hoy darás el salto hacia el paradigma más utilizado en el desarrollo de software moderno: la Programación Orientada a Objetos (POO). Dejarás de pensar únicamente en funciones sueltas y empezarás a modelar entidades del mundo real mediante clases (moldes), objetos (instancias vivas), atributos (características), métodos (comportamientos) y herencia (reutilización y especialización de código).   
archive.jeanerica.com


El Escenario
El departamento de registro académico de una universidad necesita modernizar su plataforma de matrícula. En la institución conviven distintas personas (como profesores y estudiantes) que comparten datos básicos, pero tienen roles diferentes. Tu misión es diseñar una arquitectura orientada a objetos donde una clase base Persona herede sus propiedades a una clase Estudiante, y donde existan objetos de tipo Materia que el estudiante pueda inscribir validando que no supere su límite máximo de créditos ni repita asignaturas ya matriculadas.


Requisitos Técnicos del Programa


Clase Padre (Persona): Define los atributos comunes (nombre, documento) en su constructor __init__ y un método presentarse() que devuelva una cadena con sus datos básicos.   
Valentin's Blog - Hashnode


Herencia (Estudiante(Persona)): Crea la subclase Estudiante que herede de Persona usando super().__init__(). Añade atributos propios como carrera, codigo_estudiantil, creditos_maximos (por ejemplo, 18) y una lista vacía materias_inscritas.   
3.0 University


Clase Independiente (Materia): Modela cada asignatura con los atributos codigo, nombre, creditos y docente, además del método especial __str__ para imprimirla de forma legible en consola.


Métodos de negocio y encapsulamiento: Dentro de Estudiante, implementa:


calcular_creditos_actuales(): Suma los créditos de todas las materias inscritas.


inscribir_materia(materia): Valida que la materia no esté inscrita previamente y que sumar sus créditos no supere creditos_maximos.


retirar_materia(codigo_materia): Permite cancelar una materia inscrita liberando sus créditos.


mostrar_horario(): Imprime el resumen académico del estudiante con sus materias y créditos disponibles.


Solución Comentada Línea por Línea