-- ¿De qué años son las películas?
SELECT strftime('%Y', fecha_estreno) AS anio,
       COUNT(*)                      AS peliculas
FROM peliculas
WHERE fecha_estreno IS NOT NULL
GROUP BY anio
ORDER BY anio;
