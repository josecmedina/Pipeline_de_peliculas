"""Paso 2: leer los JSON, limpiarlos y cargarlos en tablas de SQLite."""
import json

ACTORES_POR_PELICULA = 5


def limpiar(dato):
    """Se queda con los campos útiles y convierte los vacíos en None."""
    return {
        "id": dato["id"],
        "titulo": (dato.get("title") or "").strip(),
        "fecha_estreno": dato.get("release_date") or None,
        "duracion_min": dato.get("runtime") or None,  # TMDB usa 0 si no la conoce
        "puntuacion": dato.get("vote_average"),
        "votos": dato.get("vote_count") or 0,
    }


def transformar(conexion, carpeta, archivo_sql):
    """Vuelve a crear las tablas y las llena. Devuelve cuántas películas cargó."""
    conexion.executescript(archivo_sql.read_text(encoding="utf-8"))
    total = 0

    for archivo in sorted(carpeta.glob("*.json")):
        dato = json.loads(archivo.read_text(encoding="utf-8"))
        pelicula = limpiar(dato)

        conexion.execute(
            """INSERT INTO peliculas
               VALUES (:id, :titulo, :fecha_estreno, :duracion_min, :puntuacion, :votos)""",
            pelicula,
        )

        for genero in dato.get("genres", []):
            conexion.execute(
                "INSERT OR IGNORE INTO generos VALUES (?, ?)", (genero["id"], genero["name"])
            )
            conexion.execute(
                "INSERT OR IGNORE INTO pelicula_genero VALUES (?, ?)",
                (pelicula["id"], genero["id"]),
            )

        reparto = dato.get("credits", {}).get("cast", [])
        for actor in reparto[:ACTORES_POR_PELICULA]:
            conexion.execute(
                "INSERT OR IGNORE INTO actores VALUES (?, ?)", (actor["id"], actor["name"])
            )
            conexion.execute(
                "INSERT OR IGNORE INTO pelicula_actor VALUES (?, ?)",
                (pelicula["id"], actor["id"]),
            )
        total += 1

    conexion.commit()
    print(f"  Películas cargadas: {total}")
    return total
