"""Genera data/ventas_detalle.csv (sintético, semilla fija): una fila por producto vendido en un pedido."""
import random
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

random.seed(11)
RAIZ = Path(__file__).resolve().parent.parent
PRODUCTOS = [("Audífonos Bluetooth", "Electrónica", 799), ("Teclado mecánico", "Electrónica", 1299), ("Smartwatch", "Electrónica", 1899),
             ("Cafetera", "Hogar", 1099), ("Lámpara LED", "Hogar", 329), ("Aspiradora", "Hogar", 2299),
             ("Tapete de yoga", "Deportes", 349), ("Mancuernas 5kg", "Deportes", 499),
             ("Jeans", "Moda", 699), ("Sudadera", "Moda", 599), ("Tenis urbanos", "Moda", 1199),
             ("SQL en la práctica", "Libros", 459), ("Python para datos", "Libros", 499)]
PESOS_MES = {1: 0.8, 2: 0.7, 3: 0.9, 4: 0.9, 5: 1.0, 6: 1.0, 7: 1.1, 8: 1.0, 9: 1.0, 10: 1.2, 11: 1.8, 12: 1.6}  # estacionalidad (Buen Fin, Navidad)
NOMBRES = ["Ana", "Luis", "María", "Carlos", "Sofía", "Jorge", "Laura", "Diego", "Valeria", "Pedro"]
APELLIDOS = ["García", "Pérez", "López", "Torres", "Flores", "Rivera"]
CIUDADES = ["CDMX", "Guadalajara", "Monterrey", "Puebla"]


def main():
    clientes = {i: (f"{random.choice(NOMBRES)} {random.choice(APELLIDOS)} #{i}", random.choice(CIUDADES)) for i in range(1, 301)}
    dias = [date(2024, 1, 1) + timedelta(days=i) for i in range(366)]
    pesos = [PESOS_MES[d.month] for d in dias]
    filas = []
    for idp in range(1, 2501):
        d = random.choices(dias, weights=pesos)[0]
        idc = random.choices(range(1, 301), weights=[1 / (1 + i / 40) for i in range(300)])[0]  # clientes frecuentes
        for prod, cat, precio in random.sample(PRODUCTOS, random.randint(1, 3)):
            filas.append((idp, d.isoformat(), idc, clientes[idc][0], clientes[idc][1], cat, prod, random.randint(1, 3), precio))
    cols = ["id_pedido", "fecha", "id_cliente", "cliente", "ciudad", "categoria", "producto", "cantidad", "precio_unitario"]
    out = RAIZ / "data" / "ventas_detalle.csv"
    out.parent.mkdir(exist_ok=True)
    pd.DataFrame(filas, columns=cols).to_csv(out, index=False, encoding="utf-8")
    print(f"{len(filas)} filas escritas en {out}")


if __name__ == "__main__":
    main()
