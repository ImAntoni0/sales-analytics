# Sales Analytics Dashboard

## Descripción

Sales Analytics es un proyecto de análisis de datos que utiliza información de ventas para identificar patrones comerciales, evaluar la rentabilidad de los productos y analizar el impacto de los descuentos en las ganancias.

El proyecto utiliza Python y Pandas para procesar y analizar los datos, mientras que Streamlit y Plotly permiten desarrollar un dashboard interactivo para explorar los resultados y facilitar su interpretación.

Además, el proyecto busca demostrar habilidades de programación, análisis de datos, organización del código y control de versiones.

## Tecnologías utilizadas

- **Python:** lenguaje principal de programación.
- **Pandas:** procesamiento, transformación y análisis de datos.
- **Streamlit:** desarrollo de la aplicación web interactiva.
- **Plotly:** creación de gráficas y visualizaciones interactivas.
- **Git:** control de versiones del proyecto.
- **GitHub:** almacenamiento y publicación del código fuente.
- **SQL / SQLite:** tecnologías previstas para una futura integración de bases de datos.

## Objetivos del proyecto

- Analizar los datos de ventas para identificar patrones y tendencias comerciales.
- Evaluar la rentabilidad de las categorías, subcategorías y productos.
- Identificar productos que generan pérdidas y analizar los factores relacionados con ellas.
- Investigar cómo los descuentos afectan las ganancias.
- Desarrollar un dashboard interactivo que permita visualizar los resultados y facilitar la interpretación de los datos.

## Análisis realizados

### Análisis de ventas y rentabilidad

- Análisis de ventas, ganancias y unidades vendidas por categoría.
- Evaluación de la rentabilidad por subcategoría.
- Identificación de los productos más rentables y los que generan mayores pérdidas.
- Clasificación de productos según su rentabilidad.

### Análisis de descuentos

- Evaluación de las ganancias y pérdidas según el porcentaje de descuento aplicado.
- Cálculo del margen de ganancia por nivel de descuento.
- Identificación de descuentos asociados con una mayor proporción de transacciones con pérdidas.
- Análisis de las pérdidas económicas generadas por los descuentos.

### Análisis de pedidos

- Evaluación de las ganancias y pérdidas por combinación de pedido y descuento.
- Cálculo del porcentaje de combinaciones de pedidos que generan pérdidas.
- Comparación de resultados entre diferentes niveles de descuento.

### Investigación de productos con pérdidas

Se realizó una investigación específica del producto GBC Ibimaster 500 Manual ProClick Binding System para comprender cómo los descuentos elevados afectan su rentabilidad.

Entre los resultados obtenidos se identificó que:

- El costo estimado por unidad es de $380.49.
- El precio original estimado por unidad es de $760.98.
- El precio después del descuento por unidad es de $228.29.
- Con un descuento del 70%, el producto genera una pérdida aproximada de $152.20 por unidad.
- Las transacciones de este producto realizadas con un descuento del 70% acumulan una pérdida de aproximadamente $3,957.10.

## Estructura del proyecto

- `analysis.py`: contiene las funciones utilizadas para procesar y analizar los datos de ventas.
- `app.py`: contiene la aplicación web desarrollada con Streamlit y organiza las diferentes páginas del dashboard.
- `charts.py`: contiene las funciones encargadas de crear las gráficas y visualizaciones interactivas.
- `requirements.txt`: contiene las dependencias necesarias para ejecutar el proyecto.
- `sample_superstore.xls`: conjunto de datos utilizado para realizar los análisis.
- `.gitignore`: especifica los archivos y carpetas que Git debe ignorar.
- `README.md`: documentación principal del proyecto.

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/ImAntoni0/sales-analytics.git
```

### 2. Acceder a la carpeta del proyecto

```bash
cd sales-analytics
```

### 3. Crear un entorno virtual

```bash
python -m venv venv
```

### 4. Activar el entorno virtual

En Windows:

```bash
venv\Scripts\activate
```

### 5. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 6. Ejecutar el dashboard

```bash
streamlit run app.py
```

## Funcionalidades del dashboard

### Resumen general

- Visualización de indicadores generales: ventas, ganancias y unidades vendidas.
- Comparación de resultados por categorías y subcategorías.
- Identificación de las categorías y subcategorías con mejor y peor rentabilidad.

### Análisis de productos

- Identificación de los productos más rentables y los que generan mayores pérdidas.
- Consulta de información detallada de productos específicos.
- Visualización del historial de transacciones de cada producto.
- Análisis de la rentabilidad según los descuentos aplicados.

### Análisis de descuentos

- Comparación de ganancias y pérdidas según los niveles de descuento.
- Identificación de descuentos con mayor proporción de transacciones con pérdidas.
- Análisis de pérdidas económicas por descuento.
- Evaluación de pedidos según la combinación de pedido y descuento.
- Consulta de transacciones de productos específicos según el descuento aplicado.

## Fuente de datos

El proyecto utiliza el conjunto de datos `sample_superstore.xls`, que contiene información relacionada con las ventas de productos.

Entre los datos disponibles se encuentran:

- Información de los pedidos.
- Categorías y subcategorías de productos.
- Nombres de los productos.
- Ventas y cantidades vendidas.
- Descuentos aplicados.
- Ganancias obtenidas.

Este conjunto de datos permite analizar el rendimiento comercial, evaluar la rentabilidad e investigar las pérdidas generadas por determinados productos.

## Estado del proyecto

El proyecto cuenta con un dashboard funcional que permite explorar los datos de ventas, analizar la rentabilidad de los productos y evaluar el impacto de los descuentos.

### Completado

- Configuración del entorno de desarrollo.
- Análisis exploratorio de los datos de ventas.
- Desarrollo de funciones para analizar categorías, subcategorías y productos.
- Identificación e investigación de productos con pérdidas.
- Análisis de rentabilidad según los descuentos aplicados.
- Análisis de pedidos según la combinación de pedido y descuento.
- Desarrollo del dashboard interactivo con Streamlit.
- Creación de visualizaciones interactivas con Plotly.
- Organización del código en módulos.
- Control de versiones mediante Git y GitHub.

### Próximas mejoras

- Incorporar una base de datos utilizando SQL o SQLite.
- Añadir pruebas automatizadas para comprobar las funciones de análisis.
- Mejorar la documentación técnica del proyecto.
- Publicar el dashboard para que pueda consultarse en línea.