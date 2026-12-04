# Problema 5: Cálculo y clasificación de horas semanales
# Estudiante: Juan Pablo Pedraza Prieto
# Curso: Fundamentos de Programación


# Matriz con los recursos y las horas trabajadas de lunes a viernes
HORAS_EQUIPO = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Luis", 9, 9, 8, 9, 8],
    ["Marta", 7, 8, 7, 8, 7],
    ["Carlos", 10, 9, 10, 9, 10],
    ["Prueba Cero", 0, 0, 0, 0, 0]
]

def calcular_horas_semanales(horas):
    """
    Calcula el total de horas trabajadas durante la semana.
    """
    total = 0

    for hora in horas:
        total += hora

    return total


def clasificar_jornada(total_horas):
    """
    Clasifica la jornada laboral según el total de horas semanales.
    """
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def generar_informe(matriz):
    """
    Recorre la matriz de recursos, calcula las horas semanales
    y muestra la clasificación de cada jornada.
    """
    print("===== INFORME DE HORAS SEMANALES =====")

    for recurso in matriz:
        nombre = recurso[0]
        horas = recurso[1:6]

        total_horas = calcular_horas_semanales(horas)
        clasificacion = clasificar_jornada(total_horas)

        print("\nRecurso:", nombre)
        print("Horas de lunes a viernes:", horas)
        print("Total de horas:", total_horas)
        print("Clasificación:", clasificacion)


# Ejecución principal del programa
if __name__ == "__main__":
    generar_informe(HORAS_EQUIPO)