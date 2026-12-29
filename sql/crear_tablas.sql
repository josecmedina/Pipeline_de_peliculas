-- Las tablas se borran y se crean en cada ejecución.
-- Los datos originales siguen a salvo en los archivos JSON.
DROP TABLE IF EXISTS pelicula_actor;
DROP TABLE IF EXISTS pelicula_genero;
DROP TABLE IF EXISTS actores;
DROP TABLE IF EXISTS generos;
DROP TABLE IF EXISTS peliculas;

CREATE TABLE peliculas (
    id            INTEGER PRIMARY KEY,
    titulo        TEXT NOT NULL,
    fecha_estreno TEXT,
    duracion_min  INTEGER,
    puntuacion    REAL,
    votos         INTEGER
);

CREATE TABLE generos (
    id     INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL
);

CREATE TABLE actores (
    id     INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL
);

-- Tablas puente: una película tiene varios géneros y varios actores.
CREATE TABLE pelicula_genero (
    pelicula_id INTEGER REFERENCES peliculas (id),
    genero_id   INTEGER REFERENCES generos (id),
    PRIMARY KEY (pelicula_id, genero_id)
);

CREATE TABLE pelicula_actor (
    pelicula_id INTEGER REFERENCES peliculas (id),
    actor_id    INTEGER REFERENCES actores (id),
    PRIMARY KEY (pelicula_id, actor_id)
);
