# Pipeline de películas

[Read in English](#english-summary)

Pipeline de datos en Python que descarga películas populares de la API de TMDB, las guarda en una base de datos SQLite y las muestra en un dashboard.

Responde tres preguntas:

- ¿Qué género tiene mejor puntuación promedio?
- ¿Qué actores aparecen en más películas?
- ¿De qué años son las películas?

![Dashboard con datos de ejemplo](docs/dashboard.png)

*La captura usa los datos de ejemplo, que son inventados.*

## Cómo funciona

```mermaid
flowchart LR
    A[API de TMDB] -->|extraer.py| B[Archivos JSON]
    B -->|transformar.py| C[(SQLite)]
    C --> D[calidad.py]
    C --> E[Dashboard en Streamlit]
```

- **Carga incremental:** solo descarga las películas que aún no tiene.
- **Sin duplicados:** se puede ejecutar varias veces con el mismo resultado.
- **Control de calidad:** termina con error si encuentra datos imposibles.
- **Reintentos:** vuelve a probar si la API está ocupada o falla.

## Cómo ejecutarlo

Necesitas Python 3.11 o superior.

```bash
python -m venv .venv
source .venv/bin/activate      # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

**Con datos de ejemplo** (sin clave ni internet):

```bash
python main.py --ejemplo
streamlit run dashboard.py
```

**Con datos reales:**

1. Crea una cuenta en [TMDB](https://www.themoviedb.org) y pide una API key gratuita.
2. Copia `.env.example` como `.env` y pega tu clave.
3. Ejecuta `python main.py`. Trae 5 páginas de 20 películas; usa `--paginas 10` para traer más.
4. Ejecuta `streamlit run dashboard.py`.

## Pruebas

```bash
python -m pytest
```

GitHub Actions las ejecuta en cada cambio.

## Estructura

```
main.py            ejecuta todo el pipeline
dashboard.py       página con los gráficos
src/               extraer, transformar y revisar calidad
sql/               creación de tablas y consultas del dashboard
tests/             pruebas automáticas
datos_ejemplo/     10 películas inventadas
```

## Límites

- Las películas ya descargadas no actualizan su puntuación.
- Los datos son de películas populares, no de todo el cine.

## English summary

A small Python data pipeline: it extracts popular movies from the TMDB API, stores the raw JSON, loads a relational model into SQLite, runs data quality checks and shows the results in a Streamlit dashboard. Run `python main.py --ejemplo` to try it with made-up sample data, no API key needed.

---

This product uses the TMDB API but is not endorsed or certified by TMDB.
