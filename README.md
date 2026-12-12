# 📊 Dashboard de ventas con SQL analítico

Análisis de un año de ventas (2024) usando **SQL avanzado** (CTEs, funciones de ventana, `NTILE`) y un **dashboard HTML** autocontenido con KPIs, tendencia, participación por categoría, top de productos y segmentación **RFM** de clientes.

> 📄 Documento teórico y metodológico: [`docs/teoria.md`](docs/teoria.md)

## Objetivo
Convertir datos transaccionales en información accionable para el área comercial: ¿cuándo y qué se vende más?, ¿qué categorías dependen de pocos productos?, ¿qué clientes conviene retener?

## Requisitos
- Python 3.9 o superior
- Dependencias: `pip install -r requirements.txt` (pandas ≥ 2.0, matplotlib ≥ 3.7)
- Cualquier navegador para abrir el dashboard

## Cómo ejecutarlo (paso a paso)
```bash
git clone https://github.com/DiegoCampos1003/dashboard-ventas-sql.git
cd dashboard-ventas-sql
python -m venv .venv && source .venv/bin/activate   # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/generar_datos.py   # 1. (opcional) regenera data/ventas_detalle.csv
python src/dashboard.py       # 2. ejecuta las consultas y genera output/dashboard.html
```
Abre `output/dashboard.html` en tu navegador. Las tablas de resultados también se imprimen en consola.

## Hallazgos con los datos incluidos
- **Ingresos 2024:** $9.2 M MXN en 2,500 pedidos; ticket promedio de $3,687.
- **Estacionalidad:** noviembre y diciembre ($1.21 M cada uno) casi duplican el promedio de enero a septiembre.
- **Concentración:** Electrónica + Hogar suman 65 % de los ingresos.
- **Clientes:** el segmento *Campeones* (87 clientes) genera el 57 % de los ingresos.

*(Datos sintéticos: las conclusiones ilustran el método, no un negocio real.)*

## Estructura
```
dashboard-ventas-sql/
├── README.md
├── requirements.txt
├── docs/teoria.md
├── data/ventas_detalle.csv         # insumo (≈ 365 KB)
├── sql/consultas_analiticas.sql    # 5 consultas con nombre
├── src/
│   ├── generar_datos.py
│   └── dashboard.py
└── output/dashboard.html           # resultado
```

## Habilidades demostradas
SQL analítico (window functions, `NTILE`, frames de ventana) · Storytelling con datos · Visualización con matplotlib · Segmentación RFM · Entregables reproducibles
