# 📊 Dashboard de ventas — tiendita (Streamlit)

Dashboard interactivo de ventas y ganancia de una tienda pequeña, construido
con **Streamlit, Pandas y Plotly**. Usa datos de ejemplo generados con semilla
fija, así que corre en cualquier computadora sin archivos extra.

## Qué hace
- Filtros por categoría y periodo.
- KPIs: ventas totales, ganancia, margen % y productos vendidos.
- Gráficas de ventas por categoría y por día.
- Tabla resumen por producto ordenada por ganancia, con margen %.
- Conclusión automática: qué producto deja más ganancia (vender más ≠ ganar más).
- Descarga de las ventas filtradas en CSV.

## Tecnologías
Python · Pandas · NumPy · Plotly Express · Streamlit

## Cómo ejecutarlo
```bash
git clone https://github.com/xanatperalta98/streamlit_test1.git
cd streamlit_test1
pip install -r requirements.txt
streamlit run app.py
```

## Qué demuestra este proyecto
Generación y limpieza de datos tabulares, agregaciones con `groupby`,
indicadores de negocio (ventas, ganancia, margen) y visualización interactiva
orientada a decisiones.
