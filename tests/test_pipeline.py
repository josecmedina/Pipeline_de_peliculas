import sqlite3
from pathlib import Path

import pytest

from src import extraer as modulo
from src.calidad import revisar
from src.transformar import limpiar, transformar

RAIZ = Path(__file__).parent.parent
SQL = RAIZ / "sql" / "crear_tablas.sql"
EJEMPLO = RAIZ / "datos_ejemplo"


class RespuestaFalsa:
    def __init__(self, codigo, datos=None):
        self.status_code = codigo
        self.datos = datos

    def json(self):
        return self.datos


@pytest.fixture
def conexion():
    con = sqlite3.connect(":memory:")
    yield con
    con.close()


def test_limpiar_convierte_vacios_en_none():
    fila = limpiar({"id": 1, "title": " Hola ", "release_date": "", "runtime": 0})
    assert fila["titulo"] == "Hola"
    assert fila["fecha_estreno"] is None
    assert fila["duracion_min"] is None


def test_ejecutar_dos_veces_no_duplica(conexion):
    primera = transformar(conexion, EJEMPLO, SQL)
    transformar(conexion, EJEMPLO, SQL)
    total = conexion.execute("SELECT COUNT(*) FROM peliculas").fetchone()[0]
    assert total == primera


def test_calidad_acepta_datos_buenos(conexion):
    transformar(conexion, EJEMPLO, SQL)
    assert revisar(conexion) == []


def test_calidad_detecta_puntuacion_imposible(conexion):
    transformar(conexion, EJEMPLO, SQL)
    conexion.execute("INSERT INTO peliculas VALUES (999, 'Mala', NULL, 90, 15, 1)")
    assert revisar(conexion) == ["Puntuación fuera de 0 a 10: 1"]


def test_reintenta_cuando_hay_demasiadas_peticiones(monkeypatch):
    respuestas = [RespuestaFalsa(429), RespuestaFalsa(200, {"ok": True})]
    monkeypatch.setattr(modulo.requests, "get", lambda *a, **k: respuestas.pop(0))
    monkeypatch.setattr(modulo.time, "sleep", lambda segundos: None)
    assert modulo.pedir("/prueba", "clave") == {"ok": True}


def test_solo_descarga_peliculas_nuevas(monkeypatch, tmp_path):
    def pedir_falso(ruta, api_key, **parametros):
        if ruta == "/movie/popular":
            return {"results": [{"id": 1}, {"id": 2}]}
        return {"id": int(ruta.split("/")[-1])}

    monkeypatch.setattr(modulo, "pedir", pedir_falso)
    assert modulo.extraer("clave", tmp_path, 1) == (2, 0, 0)
    assert modulo.extraer("clave", tmp_path, 1) == (0, 2, 0)
