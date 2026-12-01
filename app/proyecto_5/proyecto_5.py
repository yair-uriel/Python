# Escribe en la pantalla el título decorado del programa y deja un renglón vacío
print("=================================================\n   SISTEMA DE EVALUACIÓN CREDITICIA PYTHON 1.0\n=================================================\n")


# Pide al usuario que escriba su nombre completo y lo guarda
nombre = input("Nombre completo del solicitante: ")


# Pide la edad, se asegura de que se guarde como un número entero (sin decimales) y la almacena
edad = int(input("Edad (años): "))


# Pide cuánto dinero gana al mes, lo guarda como un número que puede llevar centavos (decimales)
ingresos = float(input("Ingresos mensuales netos ($): "))


# Pide la calificación crediticia y la guarda como un número entero
puntaje = int(input("Puntaje crediticio (0 - 1000): "))


# Pregunta si tiene deudas atrasadas, borra espacios accidentales al inicio/final y pasa la respuesta a minúsculas
mora_respuesta = input("¿Tiene deudas en mora actualmente? (si/no): ").strip().lower()


# Revisa si la respuesta fue "si" para guardar un "Sí" (Verdadero) o un "No" (Falso) en la memoria
tiene_mora = (mora_respuesta == "si")


# Muestra un mensaje avisando que se están revisando los datos
print("\nAnalizando perfil de riesgo...\n")


# Dibuja en pantalla el título de la sección donde aparecerá el resultado final
print("=================================================\n              DICTAMEN DE SOLICITUD\n=================================================")


# Revisa la primera regla: si la persona tiene menos de 18 años O si tiene deudas atrasadas
if edad < 18 or tiene_mora:
    # Muestra en pantalla que la solicitud fue rechazada
    print(f"Estado: RECHAZADO ❌")
    # Muestra el nombre de la persona que pidió el crédito
    print(f"Solicitante: {nombre}")
    
    # Si la razón fue ser menor de 18 años, muestra este mensaje explicándolo
    if edad < 18:
        print("Motivo: Debe ser mayor de 18 años para solicitar productos financieros.")
    # Si la razón fue tener deudas atrasadas, muestra este otro mensaje explicándolo
    if tiene_mora:
        print("Motivo: Presenta reportes de mora activos en el sistema.")


# Si pasó la regla anterior, revisa si gana 2500 o más, tiene 750 puntos o más, Y NO tiene deudas
elif ingresos >= 2500 and puntaje >= 750 and not tiene_mora:
    # Calcula cuánto dinero prestarle multiplicando su sueldo mensual por 4
    cupo_aprobado = ingresos * 4
    # Muestra en pantalla que el crédito fue aprobado sin problemas
    print(f"Estado: APROBADO DIRECTO ✅")
    # Muestra el nombre de la persona
    print(f"Solicitante: {nombre}")
    # Muestra la cantidad de dinero aprobada con exactamente dos decimales
    print(f"Cupo máximo autorizado: ${cupo_aprobado:.2f}")
    # Muestra un mensaje con los beneficios por su buen perfil
    print("Beneficio: Tasa preferencial sin necesidad de codeudor.")


# Si no cumplió lo anterior, revisa si gana al menos 1500 Y tiene 600 puntos o más
elif ingresos >= 1500 and puntaje >= 600:
    # Calcula un préstamo menor multiplicando su sueldo mensual por 2
    cupo_condicionado = ingresos * 2
    # Muestra en pantalla que se aprueba, pero pidiendo un requisito extra
    print(f"Estado: APROBADO CON CONDICIONES ⚠️")
    # Muestra el nombre de la persona
    print(f"Solicitante: {nombre}")
    # Muestra la cantidad de dinero pre-aprobada con dos decimales
    print(f"Cupo pre-aprobado: ${cupo_condicionado:.2f}")
    # Explica que necesita traer a alguien que respalde la deuda
    print("Requisito: Debe presentar un codeudor con ingresos demostrables.")


# Si no cumplió con ninguna de las opciones anteriores, entra aquí por descarte
else:
    # Muestra en pantalla que la solicitud fue rechazada por falta de capacidad económica
    print(f"Estado: RECHAZADO POR PERFIL FINANCIERO ❌")
    # Muestra el nombre de la persona
    print(f"Solicitante: {nombre}")
    # Explica que ni el sueldo ni el puntaje fueron suficientes
    print("Motivo: Los ingresos mensuales o el puntaje crediticio no alcanzan el mínimo requerido.")