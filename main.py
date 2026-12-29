"""Ejecuta el pipeline completo: extraer, transformar y revisar.

    python main.py             usa la API de TMDB (necesita una clave)
    python main.py --ejemplo   usa datos inventados, sin clave ni internet
"""
import argparse
import os
import sqlite3
from pathlib import Path

from dotenv import load_dotenv

from src.calidad import revisar
from src.extraer import extraer
from src.transformar import transformar

RAIZ = Path(__file__).parent
CARPETA_API = RAIZ / "datos" / "crudos"
CARPETA_EJEMPLO = RAIZ / "datos_ejemplo"
BASE_DATOS = RAIZ / "datos" / "peliculas.db"


def main():
    opciones = argparse.ArgumentParser(description="Pipeline de películas")
    opciones.add_argument("--ejemplo", action="store_true", help="usar datos inventados")
    opciones.add_argument("--paginas", type=int, default=5, help="páginas de 20 películas")
    args = opciones.parse_args()

    print("1. Extraer")
    if args.ejemplo:
        carpeta = CARPETA_EJEMPLO
        print("  Usando los datos de ejemplo")
    else:
        carpeta = CARPETA_API
        load_dotenv(RAIZ / ".env")
        api_key = os.getenv("TMDB_API_KEY")
        if not api_key:
            raise SystemExit("Falta TMDB_API_KEY en el archivo .env (o usa --ejemplo)")
        extraer(api_key, carpeta, args.paginas)

    BASE_DATOS.parent.mkdir(exist_ok=True)
    conexion = sqlite3.connect(BASE_DATOS)

    print("2. Transformar y cargar")
    transformar(conexion, carpeta, RAIZ / "sql" / "crear_tablas.sql")

    print("3. Revisar calidad")
    errores = revisar(conexion)
    conexion.close()

    if errores:
        raise SystemExit("El pipeline terminó con errores: " + "; ".join(errores))
    print("Listo. Abre el dashboard con: streamlit run dashboard.py")


if __name__ == "__main__":
    main()
