import sqlite3
import pandas as pd


def obtener_conexion():
    conexion = sqlite3.connect("sales.db")
    return conexion


def crear_tabla():

    conexion = obtener_conexion()

    try:
        conexion.execute("""
            CREATE TABLE IF NOT EXISTS ventas (
                "Row ID" INTEGER PRIMARY KEY,
                "Order ID" TEXT,
                "Order Date" TEXT,
                "Ship Date" TEXT,
                "Ship Mode" TEXT,
                "Customer ID" TEXT,
                "Customer Name" TEXT,
                "Segment" TEXT,
                "Country/Region" TEXT,
                "City" TEXT,
                "State/Province" TEXT,
                "Postal Code" TEXT,
                "Region" TEXT,
                "Product ID" TEXT,
                "Category" TEXT,
                "Sub-Category" TEXT,
                "Product Name" TEXT,
                "Sales" REAL,
                "Quantity" INTEGER,
                "Discount" REAL,
                "Profit" REAL
            )
        """)

        conexion.commit()

    finally:
        conexion.close()


def importar_datos():

    conexion = obtener_conexion()

    try:
        registros = conexion.execute(
            "SELECT COUNT(*) FROM ventas"
        ).fetchone()[0]

        if registros == 0:

            df = pd.read_excel("sample_superstore.xls")

            df["Order Date"] = df["Order Date"].dt.strftime("%Y-%m-%d")
            df["Ship Date"] = df["Ship Date"].dt.strftime("%Y-%m-%d")

            df.to_sql(
                "ventas",
                conexion,
                if_exists="append",
                index=False
            )

            print("Registros importados:", len(df))

        else:
            print("La tabla ya contiene datos")

    finally:
        conexion.close()


if __name__ == "__main__":
    crear_tabla()
    importar_datos()