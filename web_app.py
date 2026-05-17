import streamlit as st
import pandas as pd
import numpy as np
from fpdf import FPDF

# --- 1. CONFIGURACIÓN ---
st.set_page_config(page_title="Calculador de Reservas | UNAP", layout="wide")

# --- 2. CSS INDUSTRIAL ---
st.markdown("""
    <style>
    .stApp { background-color: #ffffff; }
    .sidebar-header {
        background-color: #001f3f; color: white; padding: 12px;
        border-radius: 5px; font-weight: 900; text-align: center;
        margin-bottom: 20px; text-transform: uppercase;
        border-left: 6px solid #3b82f6; font-size: 1.1rem;
    }
    .metric-card {
        background-color: #f8fafc; border: 2px solid #e2e8f0;
        padding: 25px; border-radius: 15px; text-align: center;
    }
    .section-header {
        color: #001f3f; font-size: 1.5rem; font-weight: 900;
        border-left: 8px solid #3b82f6; padding-left: 15px;
        margin: 40px 0 20px 0; text-transform: uppercase;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 3. PARÁMETROS (SOLO RESERVAS) ---
with st.sidebar:
    st.markdown('<p class="sidebar-header">DATOS DEL BLOQUE</p>', unsafe_allow_html=True)
    vol = st.number_input("Volumen Total (m3)", value=100000)
    dens = st.number_input("Densidad (t/m3)", value=2.70)
    ley_p = st.number_input("Ley de Cabeza (%)", value=1.50)
    dil = st.number_input("Dilución Operativa (%)", value=10.0) / 100
    rec = st.slider("Recuperación Metalúrgica (%)", 0, 100, 90) / 100

# Lógica Técnica
ton_t = vol * dens
ley_d = ley_p * (1 - dil)
ton_reserva = ton_t * 0.95  # Factor de disponibilidad
metal_r = ton_reserva * (ley_d / 100) * rec

# --- 4. INTERFAZ ---
st.markdown("""
    <div style="text-align:center; padding: 20px 0;">
        <h1 style="color: #001f3f; font-weight: 900; margin:0;">UNIVERSIDAD NACIONAL DEL ALTIPLANO</h1>
        <p style="color: #3b82f6; font-weight: 700; letter-spacing: 2px;">CÁLCULO TÉCNICO DE RESERVAS MINERAS</p>
    </div>
""", unsafe_allow_html=True)

st.markdown("<div class='section-header'>Resultados del Balance de Masa</div>", unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)

res_list = [
    ("Tonelaje Geológico", f"{ton_t:,.0f} T", c1),
    ("Ley Diluida", f"{ley_d:.4f} %", c2),
    ("Reservas Extraíbles", f"{ton_reserva:,.0f} T", c3),
    ("Fino Recuperable", f"{metal_r:,.2f} T", c4)
]

for label, val, col in res_list:
    col.markdown(f"""
        <div class="metric-card">
            <div style="color: #64748b; font-weight: 700; font-size: 0.8rem;">{label}</div>
            <div style="color: #0f172a; font-size: 1.8rem; font-weight: 900;">{val}</div>
        </div>
    """, unsafe_allow_html=True)

# --- 5. REPORTE ---
def make_pdf():
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, "REPORTE DE RESERVAS - UNA PUNO", ln=True, align='C')
    pdf.ln(10)
    pdf.set_font("Arial", '', 12)
    pdf.cell(0, 10, f"Tonelaje Total: {ton_t:,.0f} T", 1, 1)
    pdf.cell(0, 10, f"Ley Diluida: {ley_d:.4f} %", 1, 1)
    pdf.cell(0, 10, f"Metal Recuperable: {metal_r:,.2f} T", 1, 1)
    return bytes(pdf.output())

st.divider()
st.download_button("📥 DESCARGAR BALANCE DE RESERVAS PDF", data=make_pdf(), file_name="Reservas_Mineras_UNAP.pdf", use_container_width=True)