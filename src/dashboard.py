"""Carga el CSV en SQLite (memoria), ejecuta sql/consultas_analiticas.sql y genera output/dashboard.html"""
import base64
import io
import re
import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
CSV = RAIZ / "data" / "ventas_detalle.csv"
SQL = RAIZ / "sql" / "consultas_analiticas.sql"
SALIDA = RAIZ / "output" / "dashboard.html"
COLOR = "#2563eb"


def consultas() -> dict:
    partes = re.split(r"(?m)^-- name: (\w+)\s*$", SQL.read_text(encoding="utf-8"))
    return dict(zip(partes[1::2], partes[2::2]))


def png(fig) -> str:
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=110, bbox_inches="tight")
    plt.close(fig)
    return base64.b64encode(buf.getvalue()).decode()


def img(b64, titulo):
    return f'<div class="card"><h3>{titulo}</h3><img src="data:image/png;base64,{b64}"></div>'


def main():
    if not CSV.exists():
        raise SystemExit("Falta el CSV. Ejecuta: python src/generar_datos.py")
    con = sqlite3.connect(":memory:")
    pd.read_csv(CSV).to_sql("ventas", con, index=False)
    q = {k: pd.read_sql_query(v, con) for k, v in consultas().items()}
    k = q["kpis"].iloc[0]

    fig, ax = plt.subplots(figsize=(7, 3.4))
    m = q["ingresos_mensuales"]
    ax.bar(m["mes"], m["ingresos"], color=COLOR, alpha=.45, label="Ingresos")
    ax.plot(m["mes"], m["media_movil_3m"], color="#dc2626", marker="o", label="Media móvil 3 m")
    ax.tick_params(axis="x", rotation=60); ax.legend(); ax.set_ylabel("MXN")
    g1 = png(fig)

    fig, ax = plt.subplots(figsize=(7, 3.4))
    c = q["ingresos_categoria"]
    ax.barh(c["categoria"][::-1], c["ingresos"][::-1], color=COLOR)
    for i, (v, p) in enumerate(zip(c["ingresos"][::-1], c["pct_total"][::-1])):
        ax.text(v, i, f" {p}%", va="center")
    ax.set_xlabel("MXN")
    g2 = png(fig)

    fig, ax = plt.subplots(figsize=(7, 3.4))
    t = q["top_productos"]
    ax.barh(t["producto"][::-1], t["ingresos"][::-1], color="#0891b2")
    ax.set_xlabel("MXN")
    g3 = png(fig)

    fig, ax = plt.subplots(figsize=(7, 3.4))
    r = q["segmentos_rfm"]
    ax.bar(r["segmento"], r["ingresos"], color=["#16a34a", "#2563eb", "#f59e0b", "#9ca3af"][:len(r)])
    for i, (n, v) in enumerate(zip(r["clientes"], r["ingresos"])):
        ax.text(i, v, f"{n} clientes", ha="center", va="bottom")
    ax.set_ylabel("MXN")
    g4 = png(fig)

    html = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Dashboard de ventas 2024</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{{font-family:system-ui,sans-serif;background:#f3f4f6;margin:0;padding:24px;color:#111827}}
h1{{margin:0 0 16px}}.kpis{{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:16px}}
.kpi{{background:#fff;border-radius:10px;padding:14px 20px;flex:1;min-width:150px}}
.kpi b{{display:block;font-size:1.6rem;color:{COLOR}}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(380px,1fr));gap:16px}}
.card{{background:#fff;border-radius:10px;padding:14px}}.card h3{{margin:0 0 8px;font-size:1rem}}img{{max-width:100%}}</style></head><body>
<h1>Dashboard de ventas 2024</h1>
<div class="kpis">
<div class="kpi">Ingresos<b>${k.ingresos:,.0f}</b></div>
<div class="kpi">Pedidos<b>{k.pedidos:,}</b></div>
<div class="kpi">Clientes<b>{k.clientes:,}</b></div>
<div class="kpi">Ticket promedio<b>${k.ticket_promedio:,.0f}</b></div></div>
<div class="grid">{img(g1, "Ingresos mensuales y tendencia")}{img(g2, "Participación por categoría")}
{img(g3, "Top 8 productos por ingresos")}{img(g4, "Segmentación RFM de clientes")}</div>
</body></html>"""
    SALIDA.parent.mkdir(exist_ok=True)
    SALIDA.write_text(html, encoding="utf-8")
    for nombre, df in q.items():
        print(f"\n== {nombre} ==\n{df.to_string(index=False)}")
    print(f"\nDashboard generado: {SALIDA}")


if __name__ == "__main__":
    main()
