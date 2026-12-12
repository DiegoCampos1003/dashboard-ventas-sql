-- name: kpis
SELECT COUNT(DISTINCT id_pedido)                          AS pedidos,
       COUNT(DISTINCT id_cliente)                         AS clientes,
       ROUND(SUM(cantidad * precio_unitario), 2)          AS ingresos,
       ROUND(SUM(cantidad * precio_unitario) * 1.0
             / COUNT(DISTINCT id_pedido), 2)              AS ticket_promedio
FROM ventas;

-- name: ingresos_mensuales
WITH mensual AS (
    SELECT strftime('%Y-%m', fecha) AS mes,
           SUM(cantidad * precio_unitario) AS ingresos
    FROM ventas
    GROUP BY mes
)
SELECT mes,
       ROUND(ingresos, 2) AS ingresos,
       ROUND(AVG(ingresos) OVER (ORDER BY mes ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS media_movil_3m
FROM mensual
ORDER BY mes;

-- name: ingresos_categoria
SELECT categoria,
       ROUND(SUM(cantidad * precio_unitario), 2) AS ingresos,
       ROUND(100.0 * SUM(cantidad * precio_unitario)
             / SUM(SUM(cantidad * precio_unitario)) OVER (), 1) AS pct_total
FROM ventas
GROUP BY categoria
ORDER BY ingresos DESC;

-- name: top_productos
SELECT producto, categoria,
       SUM(cantidad) AS unidades,
       ROUND(SUM(cantidad * precio_unitario), 2) AS ingresos
FROM ventas
GROUP BY producto, categoria
ORDER BY ingresos DESC
LIMIT 8;

-- name: segmentos_rfm
-- Segmentación RFM simple: recencia, frecuencia y monto en terciles (NTILE)
WITH base AS (
    SELECT id_cliente,
           CAST(julianday((SELECT MAX(fecha) FROM ventas)) - julianday(MAX(fecha)) AS INTEGER) AS recencia_dias,
           COUNT(DISTINCT id_pedido) AS frecuencia,
           SUM(cantidad * precio_unitario) AS monto
    FROM ventas
    GROUP BY id_cliente
),
puntos AS (
    SELECT *,
           NTILE(3) OVER (ORDER BY recencia_dias DESC) AS r,   -- 3 = más reciente
           NTILE(3) OVER (ORDER BY frecuencia)         AS f,
           NTILE(3) OVER (ORDER BY monto)              AS m
    FROM base
)
SELECT CASE WHEN r + f + m >= 8 THEN 'Campeones'
            WHEN r + f + m >= 6 THEN 'Leales'
            WHEN r + f + m >= 4 THEN 'En riesgo'
            ELSE 'Inactivos' END AS segmento,
       COUNT(*) AS clientes,
       ROUND(SUM(monto), 2) AS ingresos,
       ROUND(AVG(monto), 2) AS monto_promedio
FROM puntos
GROUP BY segmento
ORDER BY ingresos DESC;
