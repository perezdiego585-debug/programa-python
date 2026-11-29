# Nombre del estudiante: Diego Armando Pérez Avellaneda
# Grupo: 213022_453
# Programa: Ingeniería Industrial
# Fase 5 - Evaluación Final POA
# Problema 5: Horas trabajadas por un equipo durante la semana

# Matriz con el formato: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
horas_equipo = [
    ["Ana Torres", 8, 8, 8, 8, 8],
    ["Carlos Ruiz", 9, 9, 8, 9, 8],
    ["Laura Gómez", 7, 8, 6, 8, 7],
    ["Pedro Díaz", 10, 9, 10, 8, 9]
]

# Si el total de horas semanales es mayor a este valor, hay sobretiempo
LIMITE_HORAS = 40


def calcular_total_semanal(fila):
    """Suma las horas de lunes a viernes de un recurso.

    La posición 0 de la fila es el nombre, por eso el ciclo
    empieza en la posición 1.
    """
    total = 0
    for dia in range(1, len(fila)):
        total = total + fila[dia]
    return total


def clasificar_jornada(total_horas):
    """Clasifica la jornada laboral según el total de horas de la semana.

    Más de 40 horas: Sobretiempo. 40 horas o menos: Horario estándar.
    """
    if total_horas > LIMITE_HORAS:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def mostrar_informe(matriz):
    """Recorre la matriz e imprime el informe de cada recurso."""
    print("=== INFORME DE HORAS SEMANALES ===")
    for fila in matriz:
        nombre = fila[0]
        total = calcular_total_semanal(fila)
        jornada = clasificar_jornada(total)
        print(f"Recurso: {nombre} | Total de horas: {total} | Jornada: {jornada}")


mostrar_informe(horas_equipo)
