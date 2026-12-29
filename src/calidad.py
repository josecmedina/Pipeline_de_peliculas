"""Paso 3: comprobar que los datos cargados tienen sentido."""

# Cada consulta cuenta filas con problemas. Lo correcto es que devuelva 0.
REGLAS = {
    "Películas sin título": "SELECT COUNT(*) FROM peliculas WHERE titulo = ''",
    "Puntuación fuera de 0 a 10": """
        SELECT COUNT(*) FROM peliculas
        WHERE puntuacion IS NULL OR puntuacion NOT BETWEEN 0 AND 10""",
    "Duración negativa": "SELECT COUNT(*) FROM peliculas WHERE duracion_min < 0",
    "Fecha con formato incorrecto": """
        SELECT COUNT(*) FROM peliculas
        WHERE fecha_estreno IS NOT NULL AND date(fecha_estreno) IS NULL""",
}


def revisar(conexion):
    """Devuelve la lista de reglas que no se cumplen."""
    errores = []
    if conexion.execute("SELECT COUNT(*) FROM peliculas").fetchone()[0] == 0:
        errores.append("La tabla peliculas está vacía")

    for nombre, consulta in REGLAS.items():
        cantidad = conexion.execute(consulta).fetchone()[0]
        print(f"  {'OK   ' if cantidad == 0 else 'ERROR'} {nombre}: {cantidad}")
        if cantidad > 0:
            errores.append(f"{nombre}: {cantidad}")
    return errores
