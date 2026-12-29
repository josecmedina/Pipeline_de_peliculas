"""Paso 1: pedir las películas a la API de TMDB y guardarlas sin modificar."""
import json
import time

import requests

URL_BASE = "https://api.themoviedb.org/3"
MAX_INTENTOS = 3


def pedir(ruta, api_key, **parametros):
    """Hace una petición a TMDB. Si falla por algo temporal, reintenta."""
    parametros.update({"api_key": api_key, "language": "es-ES"})

    for intento in range(1, MAX_INTENTOS + 1):
        try:
            respuesta = requests.get(URL_BASE + ruta, params=parametros, timeout=10)
        except (requests.ConnectionError, requests.Timeout):
            print(f"  Sin conexión en {ruta} (intento {intento})")
        else:
            if respuesta.status_code == 200:
                return respuesta.json()
            if respuesta.status_code == 401:
                raise SystemExit("TMDB rechazó la clave. Revisa TMDB_API_KEY en tu .env")
            print(f"  Error {respuesta.status_code} en {ruta} (intento {intento})")
            # 429 = demasiadas peticiones, 5xx = falla del servidor.
            # Otros errores (por ejemplo 404) no se arreglan reintentando.
            if respuesta.status_code != 429 and respuesta.status_code < 500:
                return None

        if intento < MAX_INTENTOS:
            time.sleep(2 * intento)

    return None


def extraer(api_key, carpeta, paginas):
    """Descarga solo las películas que todavía no están en la carpeta."""
    carpeta.mkdir(parents=True, exist_ok=True)
    nuevas = omitidas = fallidas = 0

    for pagina in range(1, paginas + 1):
        listado = pedir("/movie/popular", api_key, page=pagina)
        if listado is None:
            print(f"  No se pudo leer la página {pagina}")
            fallidas += 1
            continue

        for pelicula in listado["results"]:
            archivo = carpeta / f"{pelicula['id']}.json"
            if archivo.exists():
                omitidas += 1
                continue

            detalle = pedir(f"/movie/{pelicula['id']}", api_key, append_to_response="credits")
            if detalle is None:
                fallidas += 1
                continue

            texto = json.dumps(detalle, ensure_ascii=False, indent=2)
            archivo.write_text(texto, encoding="utf-8")
            nuevas += 1

    print(f"  Nuevas: {nuevas} | Ya existían: {omitidas} | Fallidas: {fallidas}")
    return nuevas, omitidas, fallidas
