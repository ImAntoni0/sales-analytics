import streamlit as st

from analysis import (
    analizar_categorias_sql,
    analizar_subcategorias_sql,
    analizar_productos_sql,
    analizar_productos_perdidas_sql,
    analizar_descuentos_sql,
    analizar_perdidas_por_descuentos_sql,
    analizar_transacciones_producto_sql,
    analizar_transacciones_producto_descuento_sql,
    analizar_costos_transacciones,
    indicadores_generales_sql,
    analizar_pedidos_por_descuento_sql,
)

from charts import (
    grafica_ganancias_categorias,
    grafica_ganancias_subcategorias,
    grafica_ganancias_descuentos,
    grafica_precios_producto,
    grafica_porcentaje_perdidas_descuentos,
    grafica_perdidas_economicas_descuentos,
    grafica_top_productos_rentables,
    grafica_top_productos_perdidas,
    grafica_tasa_perdidas_pedidos,
    grafica_perdidas_pedidos,
    grafica_ganancias_pedidos,
    grafica_combinaciones_por_resultado,
)

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

resultado_categorias = analizar_categorias_sql()

resultado_subcategorias = analizar_subcategorias_sql()

resultado_productos = analizar_productos_sql()

resultado_productos_perdidas = analizar_productos_perdidas_sql()

resultado_descuentos = analizar_descuentos_sql()

resultado_perdidas_descuentos = analizar_perdidas_por_descuentos_sql()

resultado_indicadores_generales = indicadores_generales_sql().iloc[0]

resultado_pedidos_descuentos = analizar_pedidos_por_descuento_sql()

tabla_pedidos_descuentos = resultado_pedidos_descuentos.reset_index().copy()

tabla_pedidos_descuentos["Discount"] = (
    tabla_pedidos_descuentos["Discount"] * 100
)

tabla_pedidos_descuentos = tabla_pedidos_descuentos.rename(
    columns={
        "Discount": "Descuento (%)",
        "Losses": "Pérdidas ($)",
        "Profits": "Ganancias ($)",
        "Break-even": "Combinaciones en equilibrio",
        "Loss Combinations": "Combinaciones con pérdidas",
        "Profitable Combinations": "Combinaciones rentables",
        "Total Combinations": "Total de combinaciones",
        "Loss Rate": "Tasa de pérdidas (%)"
    }
)

st.title("Sales Analytics Dashboard")

st.caption("Exploración y análisis de datos de ventas")

if "pagina" not in st.session_state:
    st.session_state.pagina = "Resumen general"


def cambiar_pagina(nombre):
    st.session_state.pagina = nombre


st.sidebar.markdown(
    "<h2 style='text-align: center;'>Navegación</h2>",
    unsafe_allow_html=True
)
st.sidebar.divider()

st.sidebar.button(
    "Resumen general",
    type="primary" if st.session_state.pagina == "Resumen general" else "secondary",
    width="stretch",
    on_click=cambiar_pagina,
    args=("Resumen general",),
    key="nav_resumen"
)

st.sidebar.button(
    "Análisis de productos",
    type="primary" if st.session_state.pagina == "Análisis de productos" else "secondary",
    width="stretch",
    on_click=cambiar_pagina,
    args=("Análisis de productos",),
    key="nav_productos"
)

st.sidebar.button(
    "Análisis de descuentos",
    type="primary" if st.session_state.pagina == "Análisis de descuentos" else "secondary",
    width="stretch",
    on_click=cambiar_pagina,
    args=("Análisis de descuentos",),
    key="nav_descuentos"
)


pagina = st.session_state.pagina

if pagina == "Resumen general":

    st.header("Resumen general")

    st.subheader("Indicadores generales")

    ventas_totales = resultado_indicadores_generales["Sales"]
    ganancias_totales = resultado_indicadores_generales["Profit"]
    unidades_totales = resultado_indicadores_generales["Quantity"]

    col1, col2, col3 = st.columns(
        3,
        gap="medium",
        vertical_alignment="center"
        )

    with col1:
        with st.container(border=True):
            st.caption("VENTAS TOTALES")
            st.markdown(
                f"<h2>${ventas_totales:,.2f}</h2>",
                unsafe_allow_html=True
            )
            st.caption("Importe total de ventas")

    with col2:
        with st.container(border=True):
            st.caption("GANANCIAS TOTALES")
            st.markdown(
                f"<h2 style='color: #6eaa5b;'>"
                f"${ganancias_totales:,.2f}</h2>",
                unsafe_allow_html=True
            )
            st.caption("Beneficio total obtenido")

    with col3:
        with st.container(border=True):
            st.caption("UNIDADES VENDIDAS")
            st.markdown(
                f"<h2>{unidades_totales:,.0f}</h2>",
                unsafe_allow_html=True
            )
            st.caption("Cantidad total de unidades")


    col1, col2 = st.columns([5, 6], gap="large")

    with col1:
        st.subheader("Análisis de rentabilidad por categoría")
        st.dataframe(
            resultado_categorias,
            column_config={
                "_index": st.column_config.TextColumn("Categoría"),
                "Sales": st.column_config.NumberColumn(
                    "Ventas",
                    format="$%,.2f"
                ),
                "Profit": st.column_config.NumberColumn(
                    "Ganancias",
                    format="$%,.2f"
                ),
                "Quantity": st.column_config.NumberColumn(
                    "Unidades",
                    format="%.0f"
                ),
                "Discount": st.column_config.NumberColumn(
                    "Descuento promedio",
                    format="percent"
                ),
                "Profit Margin": st.column_config.NumberColumn(
                    "Margen de ganancia",
                    format="%.2f%%"
                )
            },
            hide_index=False,
            width="stretch"
        )

    with col2:
        fig = grafica_ganancias_categorias(resultado_categorias)
        st.plotly_chart(fig, width="stretch")




    st.subheader("Análisis de rentabilidad por subcategoría")

    st.dataframe(
        resultado_subcategorias,
        column_config={
            "_index": st.column_config.TextColumn("Subcategoría"),
            "Sales": st.column_config.NumberColumn(
                "Ventas",
                format="$%,.2f"
            ),
            "Profit": st.column_config.NumberColumn(
                "Ganancias",
                format="$%,.2f"
            ),
            "Quantity": st.column_config.NumberColumn(
                "Unidades",
                format="%.0f"
            ),
            "Discount": st.column_config.NumberColumn(
                "Descuento promedio",
                format="percent"
            ),
            "Profit Margin": st.column_config.NumberColumn(
                "Margen de ganancia",
                format="%.2f%%"
            )
        },
        hide_index=False,
        width="stretch"
    )


    fig = grafica_ganancias_subcategorias(resultado_subcategorias)
    st.plotly_chart(fig, width="stretch")

    mayor_ganancia = resultado_subcategorias.loc[
        resultado_subcategorias["Profit"].idxmax()
    ]

    mayor_perdida = resultado_subcategorias.loc[
        resultado_subcategorias["Profit"].idxmin()
    ]

    nombre_mayor_ganancia = mayor_ganancia.name[1]
    nombre_mayor_perdida = mayor_perdida.name[1]


    st.subheader("Hallazgos principales")

    col1, col2 = st.columns(2, gap="large")

    with col1:
        with st.container(border=True):
            st.caption("SUBCATEGORÍA MÁS RENTABLE")

            st.markdown(f"### {nombre_mayor_ganancia}")

            st.markdown(
                f"<h2 style='color: #6eaa5b;'>"
                f"${mayor_ganancia['Profit']:,.2f}</h2>",
                unsafe_allow_html=True
            )

    with col2:
        with st.container(border=True):
            st.caption("SUBCATEGORÍA CON MAYORES PÉRDIDAS")

            st.markdown(f"### {nombre_mayor_perdida}")

            st.markdown(
                f"<h2 style='color: #c13e3e;'>"
                f"${mayor_perdida['Profit']:,.2f}</h2>",
                unsafe_allow_html=True
            )


elif pagina == "Análisis de productos":

    productos_rentables = resultado_productos[
        resultado_productos["Profit"] > 0
    ]

    productos_no_rentables = resultado_productos[
        resultado_productos["Profit"] < 0
    ]

    productos_punto_equilibrio = resultado_productos[
        resultado_productos["Profit"] == 0
    ]


    cantidad_productos_rentables = len(productos_rentables)

    cantidad_productos_no_rentables = len(productos_no_rentables)

    cantidad_productos_punto_equilibrio = len(productos_punto_equilibrio)

    porcentaje_productos_rentables = (
        cantidad_productos_rentables / len(resultado_productos)
    ) * 100

    porcentaje_productos_no_rentables = (
        cantidad_productos_no_rentables / len(resultado_productos)
    ) * 100

    porcentaje_productos_punto_equilibrio = (
        cantidad_productos_punto_equilibrio / len(resultado_productos)
    ) * 100

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label="Productos rentables",
            value=cantidad_productos_rentables,
            delta=f"{porcentaje_productos_rentables:.1f}% del total"
        )

    with col2:
        st.metric(
            label="Productos no rentables",
            value=cantidad_productos_no_rentables,
            delta=f"{porcentaje_productos_no_rentables:.1f}% del total"
        )

    with col3:
        st.metric(
            label="Productos en punto de equilibrio",
            value=cantidad_productos_punto_equilibrio,
            delta=f"{porcentaje_productos_punto_equilibrio:.1f}% del total"
        )


    productos_disponibles = resultado_productos.index.tolist()

    producto_seleccionado = st.selectbox(
        "Selecciona un producto",
        productos_disponibles,
        format_func=lambda producto: producto[1]
    )

    resultado_producto_seleccionado = resultado_productos.loc[
        producto_seleccionado
    ]

    st.subheader("Detalle del producto seleccionado")

    col1, col2, col3, col4, col5 = st.columns(5)

    profit = resultado_producto_seleccionado["Profit"]

    if profit > 0:
        color_profit = "#6eaa5b"
    elif profit < 0:
        color_profit = "#C0392B"
    else:
        color_profit = "#808080"

    with col1:
        st.metric(
            "Ventas",
            f"${resultado_producto_seleccionado['Sales']:,.2f}"
        )

    with col2:
        st.markdown(
            "<p style='margin-bottom: 0; font-weight: 600;'>Ganancias</p>",
            unsafe_allow_html=True
        )

        st.markdown(
            f"<h2 style='color: {color_profit}; margin: -12px 0 0 0;'>"
            f"${profit:,.2f}</h2>",
            unsafe_allow_html=True
        )

    with col3:
        st.metric(
            "Unidades vendidas",
            f"{resultado_producto_seleccionado['Quantity']:,.0f}"
        )

    with col4:
        st.metric(
            "Descuento promedio",
            f"{resultado_producto_seleccionado['Discount']:.1%}"
        )

    with col5:
        st.metric(
            "Margen de ganancia",
            f"{resultado_producto_seleccionado['Profit Margin']:.2f}%"
        )

    id_producto = producto_seleccionado[0]
    nombre_producto = producto_seleccionado[1]

    transacciones_producto = analizar_transacciones_producto_sql(
        id_producto,
        nombre_producto
    )

    transacciones_producto = transacciones_producto.sort_values(
        by="Order Date",
        ascending=False
    )

    transacciones_perdidas = transacciones_producto[
        transacciones_producto["Profit"] < 0
    ]

    cantidad_transacciones_perdidas = len(transacciones_perdidas)

    porcentaje_transacciones_perdidas = (
        cantidad_transacciones_perdidas / len(transacciones_producto)
    ) * 100

    columnas_transacciones = [
        "Order Date",
        "Order ID",
        "Customer Name",
        "Segment",
        "Region",
        "Sales",
        "Quantity",
        "Discount",
        "Profit"
    ]

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.metric(
            "Transacciones con pérdidas",
            cantidad_transacciones_perdidas
        )

    with col2:
        st.metric(
            "Porcentaje de transacciones con pérdidas",
            f"{porcentaje_transacciones_perdidas:.2f}%"
        )

    st.subheader("Historial de transacciones")

    st.caption(
        f"Total de transacciones: {len(transacciones_producto)}"
    )

    transacciones_producto = transacciones_producto[columnas_transacciones]
    transacciones_producto = transacciones_producto.sort_values(
    by="Order Date",
    ascending=False
    )

    st.dataframe(
        transacciones_producto,
        column_config={
            "Order Date": st.column_config.DateColumn(
                "Fecha del pedido",
                format="DD/MM/YYYY"
            ),
            "Order ID": "ID del pedido",
            "Customer Name": "Cliente",
            "Segment": "Segmento",
            "Region": "Región",
            "Sales": st.column_config.NumberColumn(
                "Ventas",
                format="$%,.2f"
            ),
            "Quantity": st.column_config.NumberColumn(
                "Unidades",
                format="%,.0f"
            ),
            "Discount": st.column_config.NumberColumn(
                "Descuento",
                format="percent"
            ),
            "Profit": st.column_config.NumberColumn(
                "Ganancias",
                format="$%,.2f"
            )
        },
        hide_index=True,
        width="stretch"
    )



    st.subheader("Productos más rentables")

    productos_mas_rentables = resultado_productos.sort_values(
        "Profit",
        ascending=False
    ).head(10).reset_index()

    st.dataframe(
        productos_mas_rentables,
        column_config={
            "Product ID": "ID del producto",
            "Product Name": "Nombre del producto",
            "Sales": st.column_config.NumberColumn(
                "Ventas",
                format="$%,.2f"
            ),
            "Profit": st.column_config.NumberColumn(
                "Ganancias",
                format="$%,.2f"
            ),
            "Quantity": st.column_config.NumberColumn(
                "Unidades",
                format="%,.0f"
            ),
            "Discount": st.column_config.NumberColumn(
                "Descuento",
                format="percent"
            ),
            "Profit Margin": st.column_config.NumberColumn(
                "Margen de ganancia",
                format="%.2f%%"
            )
        },
        hide_index=True,
        width="stretch"
    )

    fig = grafica_top_productos_rentables(resultado_productos)
    st.plotly_chart(fig, width="stretch")

    st.subheader("Productos con pérdidas")

    productos_con_mayores_perdidas = resultado_productos_perdidas.sort_values(
        "Profit",
        ascending=True
    ).head(10).reset_index()

    st.dataframe(
        productos_con_mayores_perdidas,
        column_config={
            "Product ID": "ID del producto",
            "Product Name": "Nombre del producto",
            "Sales": st.column_config.NumberColumn(
                "Ventas",
                format="$%,.2f"
            ),
            "Profit": st.column_config.NumberColumn(
                "Ganancias",
                format="$%,.2f"
            ),
            "Quantity": st.column_config.NumberColumn(
                "Unidades",
                format="%,.0f"
            ),
            "Discount": st.column_config.NumberColumn(
                "Descuento",
                format="percent"
            ),
            "Profit Margin": st.column_config.NumberColumn(
                "Margen de ganancia",
                format="%.2f%%"
            )
        },
        hide_index=True,
        width="stretch"
    )

    fig = grafica_top_productos_perdidas(resultado_productos_perdidas)
    st.plotly_chart(fig, width="stretch")



elif pagina == "Análisis de descuentos":

    st.header("Rentabilidad general por descuento")

    st.subheader("Resumen de descuentos")

    resumen_descuentos = resultado_descuentos.reset_index()

    st.dataframe(
        resumen_descuentos,
        column_config={
            "Discount": st.column_config.NumberColumn(
                "Descuento",
                format="percent"
            ),
            "Sales": st.column_config.NumberColumn(
                "Ventas",
                format="$%,.2f"
            ),
            "Profit": st.column_config.NumberColumn(
                "Ganancias",
                format="$%,.2f"
            ),
            "Quantity": st.column_config.NumberColumn(
                "Unidades",
                format="%,.0f"
            ),
            "Profit Margin": st.column_config.NumberColumn(
                "Margen de ganancia",
                format="%.2f%%"
            ),
            "Loss Transactions": st.column_config.NumberColumn(
                "Transacciones con pérdidas",
                format="%d"
            ),
            "Profitable Transactions": st.column_config.NumberColumn(
                "Transacciones rentables",
                format="%d"
            ),
            "Break-even Transactions": st.column_config.NumberColumn(
                "Transacciones en equilibrio",
                format="%d"
            ),
            "Total Transactions": st.column_config.NumberColumn(
                "Total de transacciones",
                format="%d"
            ),
            "Loss Transaction Rate": st.column_config.NumberColumn(
                "Tasa de transacciones con pérdidas",
                format="%.2f%%"
            )
        },
        hide_index=True,
        width="stretch"
    )

    st.subheader("Descuentos con mayor porcentaje de pérdidas")

    descuentos_problematicos = resultado_descuentos.sort_values(
        by="Loss Transaction Rate",
        ascending=False
    ).reset_index()

    st.dataframe(
        descuentos_problematicos,
        column_config={
            "Discount": st.column_config.NumberColumn(
                "Descuento",
                format="percent"
            ),
            "Sales": st.column_config.NumberColumn(
                "Ventas",
                format="$%,.2f"
            ),
            "Profit": st.column_config.NumberColumn(
                "Ganancias",
                format="$%,.2f"
            ),
            "Quantity": st.column_config.NumberColumn(
                "Unidades",
                format="%,.0f"
            ),
            "Profit Margin": st.column_config.NumberColumn(
                "Margen de ganancia",
                format="%.2f%%"
            ),
            "Loss Transactions": st.column_config.NumberColumn(
                "Transacciones con pérdidas",
                format="%d"
            ),
            "Profitable Transactions": st.column_config.NumberColumn(
                "Transacciones rentables",
                format="%d"
            ),
            "Break-even Transactions": st.column_config.NumberColumn(
                "Transacciones en equilibrio",
                format="%d"
            ),
            "Total Transactions": st.column_config.NumberColumn(
                "Total de transacciones",
                format="%d"
            ),
            "Loss Transaction Rate": st.column_config.NumberColumn(
                "Tasa de transacciones con pérdidas",
                format="%.2f%%"
            )
        },
        hide_index=True,
        width="stretch"
    )

    fig = grafica_porcentaje_perdidas_descuentos(resultado_descuentos)
    st.plotly_chart(fig, width="stretch")

    fig = grafica_perdidas_economicas_descuentos(resultado_perdidas_descuentos)
    st.plotly_chart(fig, width="stretch")

    fig = grafica_ganancias_descuentos(resultado_descuentos)
    st.plotly_chart(fig, width="stretch")

    st.header("Análisis de pedidos por descuento")

    st.caption(
        "Agrupación de pedidos según el nivel de descuento "
        "y su resultado económico."
    )

    st.dataframe(
    tabla_pedidos_descuentos,
    hide_index=True,
    column_config={
        "Descuento (%)": st.column_config.NumberColumn(
            format="%.0f%%"
        ),
        "Pérdidas ($)": st.column_config.NumberColumn(
            format="$%,.2f"
        ),
        "Ganancias ($)": st.column_config.NumberColumn(
            format="$%,.2f"
        ),
        "Combinaciones con pérdidas": st.column_config.NumberColumn(
            format="%d"
        ),
        "Combinaciones rentables": st.column_config.NumberColumn(
            format="%d"
        ),
        "Combinaciones en equilibrio": st.column_config.NumberColumn(
            format="%d"
        ),
        "Total de combinaciones": st.column_config.NumberColumn(
            format="%d"
        ),
        "Tasa de pérdidas (%)": st.column_config.NumberColumn(
            format="%.2f%%"
        )
    },
    width="stretch"
    )

    fig = grafica_tasa_perdidas_pedidos(resultado_pedidos_descuentos)
    st.plotly_chart(fig, width="stretch")

    fig = grafica_perdidas_pedidos(resultado_pedidos_descuentos)
    st.plotly_chart(fig, width="stretch")

    fig = grafica_ganancias_pedidos(resultado_pedidos_descuentos)
    st.plotly_chart(fig, width="stretch")

    fig = grafica_combinaciones_por_resultado(resultado_pedidos_descuentos)
    st.plotly_chart(fig, width="stretch")


    st.header("Análisis de un producto específico")

    producto_seleccionado = st.selectbox(
        "Selecciona un producto",
        resultado_productos.index,
        format_func=lambda producto: producto[1]
    )

    id_producto = producto_seleccionado[0]
    nombre_producto = producto_seleccionado[1]

    transacciones_producto = analizar_transacciones_producto_sql(
        id_producto,
        nombre_producto
    )

    descuentos_disponibles = sorted(
        transacciones_producto["Discount"].unique()
    )

    descuento_seleccionado = st.selectbox(
        "Selecciona un descuento",
        descuentos_disponibles
    )

    resultado_analizar_transacciones = analizar_transacciones_producto_descuento_sql(
        id_producto,
        nombre_producto,
        descuento_seleccionado
    )

    resultado_analizar_transacciones = analizar_costos_transacciones(
        resultado_analizar_transacciones
    )

    cantidad_total = resultado_analizar_transacciones["Quantity"].sum()

    precio_original_promedio = (
        resultado_analizar_transacciones["Original Price per Unit"]
        * resultado_analizar_transacciones["Quantity"]
    ).sum() / cantidad_total

    precio_descuento_promedio = (
        resultado_analizar_transacciones["Price After Discount"]
        * resultado_analizar_transacciones["Quantity"]
    ).sum() / cantidad_total

    costo_promedio = (
        resultado_analizar_transacciones["Cost per Unit"]
        * resultado_analizar_transacciones["Quantity"]
    ).sum() / cantidad_total

    valores_grafica = {
        "Concepto": [
            "Precio original",
            "Precio con descuento",
            "Costo por unidad"
        ],
        "Precio": [
            precio_original_promedio,
            precio_descuento_promedio,
            costo_promedio
        ]
    }

    fig = grafica_precios_producto(valores_grafica)
    st.plotly_chart(fig, width="stretch")

    st.subheader("Transacciones del producto y descuento seleccionados")

    st.dataframe(
        resultado_analizar_transacciones,
        column_order=[
            "Order ID",
            "Order Date",
            "Quantity",
            "Discount",
            "Sales",
            "Profit",
            "Cost",
            "Cost per Unit",
            "Original Price per Unit",
            "Price After Discount",
            "Profit per Unit"
        ],
        column_config={
            "Order ID": st.column_config.TextColumn(
                "ID del pedido"
            ),
            "Order Date": st.column_config.DateColumn(
                "Fecha del pedido",
                format="DD/MM/YYYY"
            ),
            "Quantity": st.column_config.NumberColumn(
                "Unidades",
                format="%d"
            ),
            "Discount": st.column_config.NumberColumn(
                "Descuento",
                format="percent"
            ),
            "Sales": st.column_config.NumberColumn(
                "Ventas",
                format="$%,.2f"
            ),
            "Profit": st.column_config.NumberColumn(
                "Ganancias",
                format="$%,.2f"
            ),
            "Cost": st.column_config.NumberColumn(
                "Costo total",
                format="$%,.2f"
            ),
            "Cost per Unit": st.column_config.NumberColumn(
                "Costo por unidad",
                format="$%,.2f"
            ),
            "Original Price per Unit": st.column_config.NumberColumn(
                "Precio original por unidad",
                format="$%,.2f"
            ),
            "Price After Discount": st.column_config.NumberColumn(
                "Precio con descuento por unidad",
                format="$%,.2f"
            ),
            "Profit per Unit": st.column_config.NumberColumn(
                "Ganancia por unidad",
                format="$%,.2f"
            )
        },
        hide_index=True,
        width="stretch"
    )