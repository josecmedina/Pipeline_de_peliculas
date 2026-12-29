-- ¿Qué actores aparecen en más películas?
SELECT a.nombre AS actor,
       COUNT(*) AS peliculas
FROM actores a
JOIN pelicula_actor pa ON pa.actor_id = a.id
GROUP BY a.id, a.nombre
ORDER BY peliculas DESC, actor
LIMIT 10;
