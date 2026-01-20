import streamlit as st

# Configuración para que se adapte a pantallas chicas
st.set_page_config(page_title="3D Costos La Costa", page_icon="💰", layout="centered")

st.markdown("""
    <style>
    [data-testid="stMetricValue"] { color: #000000 !important; font-size: 1.8rem !important; }
    [data-testid="stMetricLabel"] { color: #333333 !important; font-weight: bold !important; }
    .stMetric { 
        background-color: #ffffff; 
        padding: 10px; 
        border-radius: 10px; 
        border: 1px solid #e0e0e0;
        margin-bottom: 10px;
    }
    .stNumberInput label { font-size: 1.1rem !important; }
    </style>
    """, unsafe_allow_html=True)

st.title("📱 Calculadora 3D Móvil")

# Sección de entrada de datos
with st.container():
    st.subheader("📋 Datos del Slicer")
    gramos = st.number_input("Gramos de material", min_value=0.1, value=50.0)
    horas = st.number_input("Horas de impresión", min_value=0.1, value=2.0)

with st.expander("🧵 Ajustar Precios y Máquina"):
    tipo_mat = st.selectbox("Material", ["PLA", "PETG", "SILK/TRICOLOR", "FLEX", "Otro"])
    precios_base = {"PLA": 24000, "PETG": 26000, "SILK/TRICOLOR": 38000, "FLEX": 45000, "Otro": 25000}
    precio_kg = st.number_input("Precio por KG ($)", value=precios_base[tipo_mat])
    costo_kwh = st.number_input("Luz ($/kWh)", value=125.0)
    consumo_w = st.number_input("Watts Máquina", value=150)
    desgaste_h = st.number_input("Desgaste/Hora ($)", value=80.0)
    insumos = st.number_input("Extras ($)", value=0.0)

# Cálculos
costo_filamento = (gramos / 1000) * precio_kg
costo_electrico = (consumo_w / 1000) * horas * costo_kwh
costo_desgaste = horas * desgaste_h
costo_total = costo_filamento + costo_electrico + costo_desgaste + insumos

st.divider()

# Resultados adaptados a columna única para celular
st.subheader("💰 Costos y Venta")
st.metric("COSTO TOTAL", f"${costo_total:,.2f}")

col_v1, col_v2 = st.columns(2)
col_v1.success(f"**FERIA (x4)**\n### ${costo_total * 4:,.0f}")
col_v2.success(f"**LLAVEROS (x5)**\n### ${costo_total * 5:,.0f}")

col_v3, col_v4 = st.columns(2)
col_v3.warning(f"**MAYORISTA (x3)**\n### ${costo_total * 3:,.0f}")
col_v4.warning(f"**CANTIDAD (x2)**\n### ${costo_total * 2:,.0f}")

