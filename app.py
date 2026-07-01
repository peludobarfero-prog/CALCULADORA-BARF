import io
import urllib.parse

import streamlit as st
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

st.set_page_config(page_title="Peludo Barfero - Calculadora BARF", page_icon="🐾", layout="centered")

page_style = """
<style>
.stApp { background-color: #FAF5F0; }
.main { background-color: #FAF5F0; }
body { color: #0F3A35; font-family: 'Arial Rounded MT Bold', sans-serif; }
h1, h2, h3 { color: #0F3A35; }
.hero-top { background: linear-gradient(135deg, #FCE7E4 0%, #F7F3E8 60%, #E9F6F1 100%); border-radius: 32px; padding: 32px; margin-bottom: 28px; display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:24px; }
.hero-copy { max-width: 660px; }
.hero-copy h1 { margin: 0 0 14px; font-size: 3rem; line-height: 1.05; }
.hero-copy p { margin: 0; color: #3D4D48; font-size: 1.05rem; line-height: 1.7; }
.hero-badge { display: inline-flex; align-items:center; gap: 10px; background: #F5C1B4; color: #7A3D38 !important; padding: 10px 18px; border-radius: 999px; font-weight: 700; font-size: 0.95rem; margin-bottom: 20px; }
.card-panel { background: #FFFFFF; border-radius: 28px; padding: 24px; box-shadow: 0 24px 60px rgba(18, 36, 38, 0.08); border: 1px solid rgba(34, 61, 58, 0.08); margin-bottom: 24px; }
.result-box { background: #FEEDE7; border: 1px solid #F5B8A3; border-radius: 26px; padding: 24px; text-align:center; color: #7B3B36; }
.result-box h2 { margin: 0 0 10px; font-size: 1.6rem; }
.result-box p { margin: 0; font-size: 2.4rem; font-weight: 700; }
.section-header { color: #103F37; font-size: 1.2rem; margin-bottom: 18px; }
.stButton>button { background-color: #F7964E !important; color: white !important; font-weight: 700; border-radius: 18px; border: 2px solid #F7964E; transition: 0.25s; width: 100%; height: 52px; font-size: 1rem; }
.stButton>button:hover { background-color: #DD702E !important; border-color: #DD702E; }
.btn-whatsapp { display: inline-block; width: 100%; background-color: #129E6D; color: white !important; font-weight: bold; text-align: center; padding: 14px 0; border-radius: 20px; text-decoration: none; font-size: 16px; border: 2px solid #129E6D; transition: 0.3s; margin-top: 10px; }
.btn-whatsapp:hover { background-color: #0D7A54; border-color: #0D7A54; text-decoration: none; }
.stTextInput>div>div>input, .stSelectbox>div>div>div>div, .stNumberInput>div>div>input { border-radius: 16px; }
</style>
"""

st.markdown(page_style, unsafe_allow_html=True)

st.markdown(
    """
    <div class="hero-top">
      <div class="hero-copy">
        <div class="hero-badge">Calculadora BARF</div>
        <h1>Peludo Barfero</h1>
        <p>Calculá la porción diaria ideal para tu peludo según peso, especie y nivel de actividad.</p>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="card-panel">
      <p style="margin:0; color: #4A4A4A; font-size: 1rem; line-height: 1.7;">
        Ingresá los datos de tu peludo para obtener la recomendación en gramos y descargar un resumen en PDF.
      </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.divider()

st.subheader("Datos del peludo")

nombre_peludo = st.text_input("¿Cómo se llama el peludo?", placeholder="Ej. Rocco, Luna, Kira...").strip()

col1, col2 = st.columns(2)

with col1:
    especie = st.selectbox("¿Qué peludo tenés?", ["Perro", "Gato"])
    peso = st.number_input("Peso actual (kg)", min_value=0.1, max_value=90.0, value=10.0, step=0.5)

with col2:
    if especie == "Perro":
        estado = st.selectbox(
            "Nivel de actividad / etapa",
            [
                "Sobrepeso / Sedentario",
                "Actividad normal / Paseos cortos",
                "Muy activo / Deporte / Trabajo",
                "Cachorro (2 a 4 meses)",
                "Cachorro (5 a 8 meses)",
                "Cachorro (9 a 12 meses)",
            ],
        )
        pct_map = {
            "Sobrepeso / Sedentario": 0.02,
            "Actividad normal / Paseos cortos": 0.025,
            "Muy activo / Deporte / Trabajo": 0.03,
            "Cachorro (2 a 4 meses)": 0.10,
            "Cachorro (5 a 8 meses)": 0.08,
            "Cachorro (9 a 12 meses)": 0.06,
        }
    else:
        estado = st.selectbox(
            "Nivel de actividad / etapa",
            ["Gato casero / Senior", "Gato activo", "Gato muy activo / Delgado", "Gatito en crecimiento"],
        )
        pct_map = {
            "Gato casero / Senior": 0.03,
            "Gato activo": 0.04,
            "Gato muy activo / Delgado": 0.05,
            "Gatito en crecimiento": 0.08,
        }

porcentaje = pct_map[estado]

total_diario_g = round(peso * 1000 * porcentaje, 1)

if not nombre_peludo:
    nombre_peludo = "Tu Peludo"

st.markdown(
    f"""
    <div class="card-panel result-box">
      <h2>Vianda diaria: {total_diario_g} g</h2>
      <p>Recomendado para {nombre_peludo}</p>
      <p style="font-size: 1rem; color: #4A4A4A; margin-top: 10px;">Basado en peso y nivel de actividad.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.divider()

st.subheader("Resumen y pedido")

col3, col4 = st.columns([1, 1])


def generar_pdf(nombre_peludo: str, especie: str, peso: float, estado: str, total_diario_g: float) -> bytes:
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40,
    )
    story = []

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "Title",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=24,
        textColor=HexColor("#1E3F2F"),
        alignment=1,
    )
    normal_style = ParagraphStyle(
        "Normal",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=12,
        textColor=HexColor("#333333"),
        leading=18,
    )
    bold_style = ParagraphStyle("Bold", parent=normal_style, fontName="Helvetica-Bold")

    story.append(Paragraph("🐾 Peludo Barfero", title_style))
    story.append(Spacer(1, 12))
    story.append(Paragraph(f"Nombre del peludo: <b>{nombre_peludo}</b>", normal_style))
    story.append(Paragraph(f"Especie: <b>{especie}</b>", normal_style))
    story.append(Paragraph(f"Peso actual: <b>{peso} kg</b>", normal_style))
    story.append(Paragraph(f"Nivel de actividad / etapa: <b>{estado}</b>", normal_style))
    story.append(Spacer(1, 10))
    story.append(Paragraph(f"Total diario recomendado: <b>{total_diario_g} gramos</b>", bold_style))
    story.append(Spacer(1, 20))
    story.append(Paragraph(
        "Este cálculo es una guía para formular la porción diaria del peludo en base al método BARF.", normal_style
    ))

    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()

with col3:
    pdf_data = generar_pdf(nombre_peludo, especie, peso, estado, total_diario_g)
    st.download_button(
        label="Descargar resumen PDF",
        data=pdf_data,
        file_name=f"Plan_BARF_{nombre_peludo.replace(' ', '_')}.pdf",
        mime="application/pdf",
    )

with col4:
    mensaje = urllib.parse.quote(
        f"Hola, quiero encargar una vianda BARF para {nombre_peludo}. Peso: {peso} kg, especie: {especie}, estado: {estado}."
    )
    whatsapp_url = f"https://wa.me/5492994152831?text={mensaje}"
    st.markdown(
        f'<a class="btn-whatsapp" href="{whatsapp_url}" target="_blank">💬 Consultar por WhatsApp</a>',
        unsafe_allow_html=True,
    )
