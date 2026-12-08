
import pandas as pd
from database import obtener_conexion


def analizar_categorias_sql():

    conexion = obtener_conexion()

    try:
        df = pd.read_sql_query("""
            SELECT
                Category,
                SUM(Sales) AS Sales,
                SUM(Profit) AS Profit,
                SUM(Quantity) AS Quantity,
                AVG(Discount) AS Discount,
                (SUM(Profit) / SUM(Sales)) * 100 AS "Profit Margin"
            FROM ventas
            GROUP BY Category
        """, conexion)

        df = df.set_index("Category")

        return df

    finally:
        conexion.close()


def analizar_subcategorias_sql():

    conexion = obtener_conexion()

    try:
        df = pd.read_sql_query("""
            SELECT
                Category,
                "Sub-Category",
                SUM(Sales) AS Sales,
                SUM(Profit) AS Profit,
                SUM(Quantity) AS Quantity,
                AVG(Discount) AS Discount,
                (SUM(Profit) / SUM(Sales)) * 100 AS "Profit Margin"
            FROM ventas
            GROUP BY Category, "Sub-Category"
        """, conexion)

        df = df.set_index(["Category", "Sub-Category"])

        return df

    finally:
        conexion.close()


def analizar_productos_perdidas_sql():

    conexion = obtener_conexion()

    try:
        df = pd.read_sql_query("""
            SELECT
                "Product ID",
                "Product Name",
                SUM(Sales) AS Sales,
                SUM(Profit) AS Profit,
                SUM(Quantity) AS Quantity,
                AVG(Discount) AS Discount,
                (SUM(Profit) / SUM(Sales)) * 100 AS "Profit Margin"
            FROM ventas
            GROUP BY "Product ID", "Product Name"
            HAVING SUM(Profit) < 0
            ORDER BY SUM(Profit)
        """, conexion)

        return df

    finally:
        conexion.close()


def analizar_descuentos_sql():

    conexion = obtener_conexion()

    try:
        df = pd.read_sql_query("""
            SELECT
                Discount,
                SUM(Sales) AS Sales,
                SUM(Profit) AS Profit,
                SUM(Quantity) AS Quantity,

                (SUM(Profit) / SUM(Sales)) * 100
                    AS "Profit Margin",

                SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END)
                    AS "Loss Transactions",

                SUM(CASE WHEN Profit > 0 THEN 1 ELSE 0 END)
                    AS "Profitable Transactions",

                SUM(CASE WHEN Profit = 0 THEN 1 ELSE 0 END)
                    AS "Break-even Transactions",

                COUNT(*) AS "Total Transactions",

                (
                    SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END)
                    * 100.0 / COUNT(*)
                ) AS "Loss Transaction Rate"

            FROM ventas
            GROUP BY Discount
            ORDER BY Discount
        """, conexion)

        df = df.set_index("Discount")

        return df

    finally:
        conexion.close()


def analizar_perdidas_por_descuentos_sql():

    conexion = obtener_conexion()

    try:
        df = pd.read_sql_query("""
            SELECT
                Discount,
                SUM(Sales) AS Sales,
                SUM(Profit) AS Profit,
                SUM(Quantity) AS Quantity
            FROM ventas
            WHERE Profit < 0
            GROUP BY Discount
            ORDER BY Discount
        """, conexion)

        return df

    finally:
        conexion.close()


def analizar_transacciones_producto_descuento_sql(
    id_producto, nombre_producto, descuento
):

    conexion = obtener_conexion()

    try:
        df = pd.read_sql_query("""
            SELECT *
            FROM ventas
            WHERE "Product ID" = ?
            AND "Product Name" = ?
            AND Discount = ?
        """, conexion, params=(
            id_producto,
            nombre_producto,
            descuento
        ))

        return df

    finally:
        conexion.close()


def analizar_transacciones_producto_sql(id_producto, nombre_producto):

    conexion = obtener_conexion()

    try:
        df = pd.read_sql_query("""
            SELECT *
            FROM ventas
            WHERE "Product ID" = ?
            AND "Product Name" = ?
        """, conexion, params=(id_producto, nombre_producto))

        return df

    finally:
        conexion.close()


def analizar_costos_transacciones(transacciones):

    transacciones = transacciones.copy()

    transacciones["Cost"] = (
        transacciones["Sales"] - transacciones["Profit"]
    )

    transacciones["Cost per Unit"] = (
        transacciones["Cost"] / transacciones["Quantity"]
    )

    transacciones["Original Price per Unit"] = (
        transacciones["Sales"] /
        (
            transacciones["Quantity"] *
            (1 - transacciones["Discount"])
        )
    )

    transacciones["Price After Discount"] = (
        transacciones["Original Price per Unit"] *
        (1 - transacciones["Discount"])
    )

    transacciones["Profit per Unit"] = (
        transacciones["Profit"] / transacciones["Quantity"]
    )

    return transacciones


def indicadores_generales_sql():

    conexion = obtener_conexion()

    try:
        df = pd.read_sql_query("""
            SELECT
                SUM(Sales) AS Sales,
                SUM(Profit) AS Profit,
                SUM(Quantity) AS Quantity
            FROM ventas
        """, conexion)

        return df

    finally:
        conexion.close()


def analizar_pedidos_por_descuento_sql():

    conexion = obtener_conexion()

    try:
        df = pd.read_sql_query("""
            WITH detalle_pedidos AS (

                SELECT
                    "Order ID",
                    Discount,
                    SUM(Profit) AS Profit
                FROM ventas
                GROUP BY "Order ID", Discount

            )

            SELECT
                Discount,

                SUM(CASE WHEN Profit < 0 THEN Profit ELSE 0 END)
                    AS Losses,

                SUM(CASE WHEN Profit > 0 THEN Profit ELSE 0 END)
                    AS Profits,

                SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END)
                    AS "Loss Combinations",

                SUM(CASE WHEN Profit > 0 THEN 1 ELSE 0 END)
                    AS "Profitable Combinations",

                SUM(CASE WHEN Profit = 0 THEN 1 ELSE 0 END)
                    AS "Break-even",

                COUNT(*) AS "Total Combinations",

                (
                    SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END)
                    * 100.0 / COUNT(*)
                ) AS "Loss Rate"

            FROM detalle_pedidos
            GROUP BY Discount
            ORDER BY Discount

        """, conexion)

        return df

    finally:
        conexion.close()


def analizar_productos_sql():

    conexion = obtener_conexion()

    try:
        df = pd.read_sql_query("""
            SELECT
                "Product ID",
                "Product Name",
                SUM(Sales) AS Sales,
                SUM(Profit) AS Profit,
                SUM(Quantity) AS Quantity,
                AVG(Discount) AS Discount,
                (SUM(Profit) / SUM(Sales)) * 100 AS "Profit Margin"
            FROM ventas
            GROUP BY "Product ID", "Product Name"
            ORDER BY "Product ID", "Product Name"
        """, conexion)

        df = df.set_index(["Product ID", "Product Name"])

        return df

    finally:
        conexion.close()
