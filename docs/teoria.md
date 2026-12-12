# Documento teórico y metodológico: Dashboard de ventas

## 1. ¿Por qué? (problemática y contexto)
Las áreas comerciales suelen contar con miles de transacciones pero pocas respuestas: se reporta el total vendido, sin saber cuándo crece el negocio, qué productos lo sostienen o qué clientes están a punto de abandonarlo. Los totales ocultan la estructura. Una tendencia mensual separa estacionalidad de crecimiento real; una segmentación de clientes permite enfocar esfuerzos limitados de retención en quien más aporta.

## 2. ¿Para qué? (objetivo e impacto)
**Objetivo general:** construir un tablero que responda, con SQL reproducible, las preguntas clave de desempeño comercial.

**Objetivos específicos**
1. Calcular KPIs globales (ingresos, pedidos, clientes, ticket promedio).
2. Describir la evolución temporal y suavizar el ruido con una media móvil.
3. Medir la participación por categoría y por producto.
4. Segmentar clientes con RFM para priorizar acciones comerciales.

**Impacto:** decisiones sobre inventario antes de temporada alta, enfoque de promociones y programas de lealtad.

## 3. ¿Cómo? (fundamento teórico y metodología)

### 3.1 Marco teórico
- **KPI:** indicador cuantificable alineado a un objetivo. Ticket promedio = ingresos ÷ pedidos. Se cuentan pedidos distintos (`COUNT(DISTINCT id_pedido)`) porque un pedido tiene varias filas.
- **Media móvil simple (MMS):** para la serie *yₜ*, la MMS de ventana *k* es

  `MMSₜ = (yₜ + yₜ₋₁ + … + yₜ₋ₖ₊₁) / k`

  Suaviza fluctuaciones de corto plazo para ver la tendencia. En SQL se implementa con `AVG(...) OVER (ORDER BY mes ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)`. Con *k* = 3 los primeros dos meses usan menos puntos (la ventana está incompleta).
- **Participación (%):** ingresos de un grupo ÷ ingresos totales. Se calcula con `SUM(SUM(x)) OVER ()`, que da el total global sin una subconsulta aparte.
- **Segmentación RFM:** técnica de marketing que puntúa a cada cliente por *Recency* (días desde su última compra), *Frequency* (número de pedidos) y *Monetary* (gasto total). Cada dimensión se divide en terciles con `NTILE(3)`, se suma el puntaje (3 a 9) y se asignan segmentos:

  | Puntaje R+F+M | Segmento |
  |---|---|
  | 8 – 9 | Campeones |
  | 6 – 7 | Leales |
  | 4 – 5 | En riesgo |
  | 3 | Inactivos |

- **Principios de visualización:** un gráfico por pregunta, barras para comparar categorías, líneas para el tiempo, y etiquetas directas en vez de leyendas cuando es posible (Tufte, Few).

### 3.2 Metodología paso a paso
1. **Preguntas de negocio:** se definen antes de escribir SQL (sección 2).
2. **Datos:** `ventas_detalle.csv`, una fila por producto en un pedido (5,008 filas, 2,500 pedidos, 300 clientes potenciales). Es sintético con estacionalidad (picos en noviembre y diciembre) y clientes de frecuencia desigual.
3. **Carga:** pandas lee el CSV y lo escribe en una base SQLite en memoria, para ejecutar SQL sin dependencias externas.
4. **Consultas:** cinco consultas con nombre en `sql/consultas_analiticas.sql` (`kpis`, `ingresos_mensuales`, `ingresos_categoria`, `top_productos`, `segmentos_rfm`).
5. **Visualización:** matplotlib genera cuatro gráficos que se incrustan en base64 en un HTML único, así el archivo es portable y no necesita servidor.
6. **Interpretación:** los hallazgos se documentan en el README.

### 3.3 Decisiones y supuestos
- La recencia se mide contra la **última fecha del conjunto de datos** (no contra "hoy") para que los resultados sean reproducibles.
- Los terciles asumen distribución continua; con empates `NTILE` los reparte de forma arbitraria. En producción conviene usar umbrales de negocio fijos.
- Se analiza un solo año, por lo que no se puede separar tendencia de estacionalidad con rigor.

## 4. Limitaciones y trabajo futuro
Datos sintéticos; no hay costos, por lo que no se calcula margen. Como mejoras: replicar el tablero en Power BI o Metabase conectado a una base real, añadir análisis de cohortes y retención, y comparar contra el año anterior (YoY).

## 5. Referencias
- Hughes, A. M. (1994). *Strategic Database Marketing.* (origen del análisis RFM).
- Tufte, E. *The Visual Display of Quantitative Information.*
- Documentación de SQLite: Window Functions. https://www.sqlite.org/windowfunctions.html
