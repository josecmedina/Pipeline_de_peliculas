"""Paso 4: mostrar los resultados. Ejecutar con: streamlit run dashboard.py"""
import sqlite3
from pathlib import Path

import pandas as pd
import streamlit as st

RAIZ = Path(__file__).parent
BASE_DATOS = RAIZ / "datos" / "peliculas.db"


def consultar(nombre):
    """Ejecuta un archivo de la carpeta sql y devuelve una tabla."""
    sql = (RAIZ / "sql" / f"{nombre}.sql").read_text(encoding="utf-8")
    return pd.read_sql_query(sql, conexion)


st.title("Películas populares")

if not BASE_DATOS.exists():
    st.warning("Todavía no hay datos. Ejecuta primero: python main.py --ejemplo")
    st.stop()

conexion = sqlite3.connect(BASE_DATOS)
resumen = pd.read_sql_query(
    "SELECT COUNT(*) AS total, AVG(duracion_min) AS duracion FROM peliculas", conexion
).iloc[0]

izquierda, derecha = st.columns(2)
izquierda.metric("Películas", int(resumen["total"]))
derecha.metric("Duración promedio", f"{resumen['duracion']:.0f} min")

st.subheader("Puntuación promedio por género")
st.bar_chart(
    consultar("puntuacion_por_genero"),
    x="genero", y="puntuacion_promedio", horizontal=True, sort="-puntuacion_promedio",
    x_label="", y_label="Puntuación (0 a 10)",
)

st.subheader("Películas por año de estreno")
st.bar_chart(
    consultar("estrenos_por_anio"),
    x="anio", y="peliculas", x_label="Año", y_label="Películas",
)

st.subheader("Actores que más aparecen")
st.dataframe(consultar("actores_frecuentes"), hide_index=True)

st.caption(
    "Fuente: TMDB. This product uses the TMDB API but is not endorsed or certified by TMDB. "
    "Con la opción --ejemplo, los datos son inventados."
)
conexion.close()
