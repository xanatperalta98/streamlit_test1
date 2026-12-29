"""Dashboard de ventas de una tiendita con Streamlit.

Proyecto de portafolio: datos de ejemplo generados con semilla fija,
filtros interactivos, KPIs, gráficas y descarga en CSV.
"""
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Dashboard de ventas", page_icon="📊", layout="wide")


@st.cache_data
def cargar_ventas() -> pd.DataFrame:
    rng = np.random.default_rng(7)
    productos = {
        "Refresco 600 ml": ("Bebidas", 18, 11),
        "Agua 1 L": ("Bebidas", 14, 8),
        "Papas fritas": ("Botanas", 22, 13),
        "Galletas": ("Botanas", 16, 9),
        "Cuaderno": ("Papelería", 45, 28),
        "Pluma": ("Papelería", 12, 6),
        "Leche 1 L": ("Abarrotes", 28, 21),
        "Pan dulce": ("Abarrotes", 15, 8),
    }
    fechas = pd.date_range("2026-01-01", periods=90, freq="D")
    filas = []
    for fecha in fechas:
        for _ in range(rng.integers(18, 42)):
            nombre = rng.choice(list(productos))
            categoria, precio, costo = productos[nombre]
            cantidad = int(rng.integers(1, 6))
            filas.append(
                {
                    "fecha": fecha,
                    "producto": nombre,
                    "categoria": categoria,
                    "cantidad": cantidad,
                    "precio_unitario": precio,
                    "costo_unitario": costo,
                    "venta": cantidad * precio,
                    "ganancia": cantidad * (precio - costo),
                }
            )
    return pd.DataFrame(filas)


ventas = cargar_ventas()

st.title("📊 Dashboard de ventas — tiendita")
st.caption("Datos de ejemplo. Filtra por categoría y periodo para explorar ventas y ganancia.")

st.sidebar.header("Filtros")
categorias = sorted(ventas["categoria"].unique())
seleccion = st.sidebar.multiselect("Categoría", categorias, default=categorias)
desde, hasta = st.sidebar.date_input(
    "Periodo",
    value=(ventas["fecha"].min(), ventas["fecha"].max()),
    min_value=ventas["fecha"].min(),
    max_value=ventas["fecha"].max(),
)
filtradas = ventas[
    ventas["categoria"].isin(seleccion)
    & ventas["fecha"].between(pd.Timestamp(desde), pd.Timestamp(hasta))
]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Ventas totales", f"${filtradas['venta'].sum():,.0f}")
c2.metric("Ganancia", f"${filtradas['ganancia'].sum():,.0f}")
margen = filtradas["ganancia"].sum() / max(filtradas["venta"].sum(), 1) * 100
c3.metric("Margen", f"{margen:.1f}%")
c4.metric("Productos vendidos", f"{filtradas['cantidad'].sum():,}")

col_izq, col_der = st.columns(2)
with col_izq:
    st.subheader("Ventas por categoría")
    por_categoria = filtradas.groupby("categoria", as_index=False)["venta"].sum()
    st.plotly_chart(
        px.bar(por_categoria, x="categoria", y="venta",
               labels={"categoria": "Categoría", "venta": "Ventas ($)"}),
        use_container_width=True,
    )
with col_der:
    st.subheader("Ventas por día")
    por_dia = filtradas.groupby("fecha", as_index=False)["venta"].sum()
    st.plotly_chart(
        px.line(por_dia, x="fecha", y="venta",
                labels={"fecha": "Fecha", "venta": "Ventas ($)"}),
        use_container_width=True,
    )

st.subheader("Resumen por producto")
resumen = (
    filtradas.groupby(["producto", "categoria"], as_index=False)
    .agg(unidades=("cantidad", "sum"), ventas=("venta", "sum"), ganancia=("ganancia", "sum"))
    .sort_values("ganancia", ascending=False)
)
resumen["margen_%"] = (resumen["ganancia"] / resumen["ventas"] * 100).round(1)
st.dataframe(
    resumen.style.format({"ventas": "${:,.0f}", "ganancia": "${:,.0f}"}),
    use_container_width=True,
)

if not resumen.empty:
    top = resumen.iloc[0]
    st.success(
        f"El producto que más ganancia deja es **{top['producto']}** "
        f"(${top['ganancia']:,.0f}, margen {top['margen_%']}%). "
        "Vender más no siempre es ganar más: compara ventas contra ganancia."
    )
st.download_button(
    "Descargar ventas filtradas (CSV)",
    filtradas.to_csv(index=False).encode("utf-8"),
    file_name="ventas_filtradas.csv",
    mime="text/csv",
)
