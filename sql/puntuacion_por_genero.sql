-- ¿Qué género tiene mejor puntuación promedio?
SELECT g.nombre                    AS genero,
       COUNT(*)                    AS peliculas,
       ROUND(AVG(p.puntuacion), 2) AS puntuacion_promedio
FROM peliculas p
JOIN pelicula_genero pg ON pg.pelicula_id = p.id
JOIN generos g          ON g.id = pg.genero_id
WHERE p.votos > 0
GROUP BY g.id, g.nombre
ORDER BY puntuacion_promedio DESC;
