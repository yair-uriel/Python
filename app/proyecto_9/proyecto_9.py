# Creamos un "molde" o plantilla general llamada 'Persona' para guardar datos básicos de alguien de la universidad
class Persona:
    # Esta es la receta inicial: se activa automáticamente cada vez que creamos una persona nueva
    def __init__(self, nombre, documento):
        # Guardamos el nombre dentro de la ficha personal de esta persona
        self.nombre = nombre
        # Guardamos el número de documento dentro de la ficha personal de esta persona
        self.documento = documento


    # Creamos una acción llamada 'presentarse' para que la persona pueda decir quién es
    def presentarse(self):
        # Devuelve un texto combinando su nombre y su documento entre paréntesis
        return f"{self.nombre} (ID: {self.documento})"




# Creamos un molde más específico llamado 'Estudiante' que copia todo lo que ya tiene el molde 'Persona'
class Estudiante(Persona):
    # Receta inicial del estudiante: pide los datos básicos más su código, carrera y un límite de 18 créditos por defecto
    def __init__(self, nombre, documento, codigo_estudiantil, carrera, creditos_maximos=18):
        # Le pedimos al molde general 'Persona' que se encargue de guardar el nombre y el documento para no repetir trabajo
        super().__init__(nombre, documento)
        
        # Guardamos el código único del estudiante en su ficha
        self.codigo_estudiantil = codigo_estudiantil
        # Guardamos el nombre de la carrera que estudia
        self.carrera = carrera
        # Guardamos el número máximo de créditos que tiene permitido inscribir
        self.creditos_maximos = creditos_maximos
        # Creamos una carpeta vacía (una lista) donde iremos metiendo las materias que inscriba
        self.materias_inscritas = []


    # Acción para contar cuántos créditos lleva inscritos el estudiante hasta el momento
    def calcular_creditos_actuales(self):
        # Revisa una por una las materias de su carpeta, toma los créditos de cada una y los suma todos
        return sum(materia.creditos for materia in self.materias_inscritas)


    # Acción para intentar meter una materia nueva en la carpeta del estudiante
    def inscribir_materia(self, materia):
        # Primera revisión: preguntamos si esa materia ya estaba guardada en su carpeta
        if materia in self.materias_inscritas:
            # Si ya estaba, mostramos un aviso de error en pantalla
            print(f"⚠️ Error: Ya tienes inscrita la materia '{materia.nombre}'.")
            # Detenemos esta acción aquí mismo para no inscribirla dos veces
            return


        # Calculamos cuántos créditos tendría en total si le sumamos los de esta nueva materia
        creditos_proyectados = self.calcular_creditos_actuales() + materia.creditos
        # Segunda revisión: preguntamos si esa suma supera el límite máximo permitido
        if creditos_proyectados > self.creditos_maximos:
            # Si se pasa del límite, mostramos un mensaje explicando que excedió su cupo
            print(f"❌ Cupo excedido: '{materia.nombre}' ({materia.creditos} créd.) supera tu límite de {self.creditos_maximos} créditos.")
            # Detenemos esta acción aquí mismo para no inscribirla
            return


        # Si pasó las dos revisiones sin problemas, metemos la materia dentro de su carpeta
        self.materias_inscritas.append(materia)
        # Mostramos un mensaje confirmando que la materia quedó inscrita
        print(f"✅ Inscripción exitosa: '{materia.nombre}' añadida a tu horario.")


    # Acción para sacar una materia de su carpeta usando el código de la materia
    def retirar_materia(self, codigo_materia):
        # Revisamos una por una todas las materias que el estudiante tiene en su carpeta
        for materia in self.materias_inscritas:
            # Preguntamos si el código de la materia que estamos mirando coincide con el que quiere borrar
            if materia.codigo == codigo_materia:
                # Si coincide, sacamos esa materia de la carpeta
                self.materias_inscritas.remove(materia)
                # Avisamos en pantalla que la materia fue retirada y cuántos créditos quedaron libres
                print(f"🗑️ Materia retirada: '{materia.nombre}' ({materia.creditos} créditos liberados).")
                # Terminamos la búsqueda porque ya cumplimos el objetivo
                return
        # Si revisó toda la carpeta y no encontró ese código, muestra este aviso
        print(f"⚠️ No se encontró ninguna materia inscrita con el código '{codigo_materia}'.")


    # Acción para imprimir en pantalla el resumen bonito de todo el horario del estudiante
    def mostrar_horario(self):
        # Imprime una línea decorativa dejando un renglón vacío arriba
        print("\n=======================================================")
        # Imprime el título del resumen junto con el nombre de la carrera en letras MAYÚSCULAS
        print(f"   RESUMEN DE MATRÍCULA - {self.carrera.upper()}")
        # Imprime otra línea decorativa
        print("=======================================================")
        # Muestra el nombre y documento (usando la acción del molde 'Persona') junto a su código estudiantil
        print(f"Estudiante: {self.presentarse()} | Código: {self.codigo_estudiantil}")
        # Muestra cuántos créditos lleva inscritos frente al máximo que tiene permitido
        print(f"Créditos inscritos: {self.calcular_creditos_actuales()} / {self.creditos_maximos}\n")
        
        # Pregunta si la carpeta de materias inscritas está completamente vacía
        if not self.materias_inscritas:
            # Si está vacía, muestra un aviso diciendo que aún no hay materias
            print("   (Aún no has inscrito materias en este periodo)")
        # Si NO está vacía (es decir, sí tiene materias)...
        else:
            # Recorre las materias enumerándolas desde el 1 (1, 2, 3...)
            for indice, materia in enumerate(self.materias_inscritas, start=1):
                # Imprime el número de orden y toda la información de esa materia
                print(f"   {indice}. {materia}")
        # Imprime una línea decorativa final dejando un renglón vacío abajo
        print("=======================================================\n")




# Creamos un tercer molde llamado 'Materia' para representar cada asignatura de la universidad
class Materia:
    # Receta inicial de la materia: guarda su código, su nombre, sus créditos y el profesor
    def __init__(self, codigo, nombre, creditos, docente):
        # Guarda el código de la materia (ejemplo: PSI101)
        self.codigo = codigo
        # Guarda el nombre completo de la materia
        self.nombre = nombre
        # Guarda el número de créditos que vale la materia
        self.creditos = creditos
        # Guarda el nombre del profesor que la dicta
        self.docente = docente


    # Regla especial que le dice al programa cómo escribir la materia cuando la queramos mostrar en texto
    def __str__(self):
        # Devuelve un texto ordenado así: [Código] Nombre (X créd.) - Prof. Nombre
        return f"[{self.codigo}] {self.nombre} ({self.creditos} créd.) - Prof. {self.docente}"




# Creamos la gran tarea principal que pondrá en marcha todo el sistema interactivo
def ejecutar_sistema_matricula():
    # Creamos una lista con 5 materias reales usando nuestro molde 'Materia'
    catalogo_materias = [
        # Creamos la primera materia con sus 4 datos
        Materia("PSI101", "Historia y Epistemología de la Psicología", 4, "Dra. Elena Gómez"),
        # Creamos la segunda materia
        Materia("PSI102", "Procesos Psicológicos Básicos", 4, "Dr. Roberto Méndez"),
        # Creamos la tercera materia
        Materia("EST105", "Estadística Descriptiva Aplicada", 3, "Ing. Laura Torres"),
        # Creamos la cuarta materia
        Materia("INV108", "Metodología de la Investigación", 3, "Mg. Andrés Silva"),
        # Creamos la quinta materia
        Materia("ELE201", "Neurociencia y Conducta (Electiva)", 5, "Dr. Javier Ruiz")
    ]


    # Imprime una línea decorativa de bienvenida
    print("=======================================================")
    # Imprime el título del portal universitario
    print("     PORTAL UNIVERSITARIO DE INSCRIPCIÓN (POO)")
    # Imprime otra línea decorativa
    print("=======================================================\n")


    # Pide al usuario que escriba su nombre y lo guarda
    nombre = input("Nombre completo del estudiante: ")
    # Pide al usuario que escriba su documento y lo guarda
    documento = input("Número de documento: ")
    # Pide al usuario su código estudiantil y lo guarda
    codigo = input("Código estudiantil (ej. 202660-106): ")
    # Pide al usuario el nombre de su carrera y lo guarda
    carrera = input("Programa académico: ")


    # Usamos el molde 'Estudiante' para crear al alumno con los datos que escribió y un límite de 12 créditos
    alumno = Estudiante(nombre, documento, codigo, carrera, creditos_maximos=12)


    # Iniciamos un ciclo infinito para mostrar el menú una y otra vez hasta que el usuario decida salir
    while True:
        # Muestra el encabezado del menú
        print("\n--- MENÚ DE AUTOGESTIÓN ACADÉMICA ---")
        # Muestra la opción 1
        print("[1] Ver catálogo de materias disponibles")
        # Muestra la opción 2
        print("[2] Inscribir una materia")
        # Muestra la opción 3
        print("[3] Retirar una materia")
        # Muestra la opción 4
        print("[4] Ver mi horario y créditos inscritos")
        # Muestra la opción 5
        print("[5] Finalizar matrícula")


        # Espera a que el usuario escriba un número del 1 al 5 y le borra espacios sobrantes a los lados
        opcion = input("Selecciona una opción (1-5): ").strip()


        # Revisa cuál opción escribió el usuario para decidir qué hacer
        match opcion:
            # Si el usuario escribió "1":
            case "1":
                # Muestra un título
                print("\nCatálogo disponible:")
                # Recorre las 5 materias del catálogo enumerándolas desde el 1
                for idx, mat in enumerate(catalogo_materias, start=1):
                    # Muestra el número entre corchetes y la información de la materia
                    print(f"  [{idx}] {mat}")
            # Si el usuario escribió "2":
            case "2":
                # Pide que elija un número
                print("\nSelecciona el número de la materia a inscribir:")
                # Muestra nuevamente la lista numerada del 1 al 5 para que el usuario vea los números
                for idx, mat in enumerate(catalogo_materias, start=1):
                    # Imprime cada materia con su número
                    print(f"  [{idx}] {mat}")
                # Lee el número elegido, lo convierte a número matemático y le resta 1 (porque el computador cuenta desde 0)
                seleccion = int(input("Número de materia: ")) - 1
                # Verifica que el número elegido esté dentro del rango válido de materias (entre 0 y 4)
                if 0 <= seleccion < len(catalogo_materias):
                    # Busca la materia elegida y ejecuta la acción de inscribirla en la ficha del alumno
                    alumno.inscribir_materia(catalogo_materias[seleccion])
                # Si escribió un número que no existe (por ejemplo, 9 o 0):
                else:
                    # Muestra un mensaje de error
                    print("⚠️ Selección inválida.")
            # Si el usuario escribió "3":
            case "3":
                # Pide el código de la materia, quita espacios extra y lo convierte a MAYÚSCULAS automáticamente
                cod_retiro = input("Escribe el código de la materia a retirar (ej. PSI101): ").strip().upper()
                # Ejecuta la acción de retirar esa materia de la ficha del alumno
                alumno.retirar_materia(cod_retiro)
            # Si el usuario escribió "4":
            case "4":
                # Ejecuta la acción de mostrar el resumen completo del horario
                alumno.mostrar_horario()
            # Si el usuario escribió "5":
            case "5":
                # Muestra el resumen final del horario antes de despedirse
                alumno.mostrar_horario()
                # Muestra un mensaje de despedida y éxito
                print("🎓 Matrícula confirmada. ¡Éxitos en tu semestre!")
                # Rompe el ciclo infinito para que el programa termine por completo
                break
            # Si el usuario escribió cualquier otra cosa distinta a 1, 2, 3, 4 o 5:
            case _:
                # Le avisa que esa opción no existe y el menú volverá a aparecer
                print("⚠️ Opción no válida.")




# Esta línea verifica si estamos abriendo este archivo directamente como programa principal
if __name__ == "__main__":
    # Si es así, enciende el motor y ejecuta toda la tarea del sistema de matrícula
    ejecutar_sistema_matricula()