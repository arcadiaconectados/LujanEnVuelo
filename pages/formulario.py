import folium
import pandas as pd
import streamlit as st
from streamlit_folium import st_folium

st.set_page_config(
    page_title="Formulario - Luján de Cuyo", page_icon="logo.jpg", layout="wide"
)

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,700&family=Nunito:wght@400;800&display=swap');

.stApp {
    background-color: #FFF9F1;
}

/* Regla general para el cuerpo del texto */
p, span, label, div {
    font-family: 'Nunito', sans-serif;
    color: #75614F;
}

/* Aplicar Fraunces a h1 y a todos sus elementos internos (span, div, etc.) */
h1, h1 *, [data-testid="stTitle"], [data-testid="stTitle"] * {
    font-family: 'Fraunces', serif !important;
    color: #755541 !important;
}

h2, h2 * {
    font-family: 'Nunito', sans-serif !important;
    font-weight: 800 !important;
    color: #755541 !important;
}

div[class*="st-key-tarjeta_evento_"] h3,
div[class*="st-key-tarjeta_evento_"] h3 * {
    font-family: 'Nunito', sans-serif !important;
    font-weight: 800 !important;
    color: #5A6E3A !important;
}

div[class*="st-key-tarjeta_evento_"] {
    background-color: #F2C6A8 !important;
    border: 1.5px solid #EDA34D !important;
    border-radius: 12px !important;
    padding: 15px !important;
    margin-bottom: 12px !important;
}
</style>
""",
    unsafe_allow_html=True,
)

st.title("Registra tu evento")
st.write("Seleccione la ubicación")
mapa_ubicacion = folium.Map(location=[-33.0362, -68.8775], zoom_start=12)
datos_mapa = st_folium(mapa_ubicacion, width=1100, height=350)
lat_elegida = None
lon_elegida = None

if datos_mapa and datos_mapa.get("last_clicked") is not None:
  lat_elegida = datos_mapa["last_clicked"]["lat"]
  lon_elegida = datos_mapa["last_clicked"]["lng"]
  st.success("¡Ubicación capturada con éxito!")
else:
  st.info("Aún no has hecho clic en el mapa.")

with st.form("registro_eventos"):
  Nombre = st.text_input("Nombre de la actividad")
  Descripcion = st.text_input("Descripción del evento")
  TipoEvento = st.selectbox(
      "Tipo de evento",
      ["Taller", "Feria", "Exposición", "Capacitación", "Entretenimiento"],
  )
  Fecha_seleccionada = st.date_input("Fecha")
  Horario = st.time_input("Horario")

  Distrito = st.selectbox(
      "En que distrito se realiza",
      [
          "Cacheuta",
          "Carrodilla",
          "Chacras de Coria",
          "Industrial",
          "Las Compuertas",
          "Luján de Cuyo",
          "Mayor Drummond",
          "Perdriel",
          "Potrerillos",
          "Agrelo",
          "Ugarteche",
          "El Carrizal",
          "Vistalba",
          "La Puntilla",
          "Vertientes del Pedemonte",
      ],
  )
  TipoPublico = st.selectbox(
      "Tipo de público",
      ["-13", "+13", "+18", "Adulto mayor", "Todo público"],
  )
  Contacto = st.text_input("Contacto (Teléfono, Email o Redes)")
  Imagen = st.text_input("Ingrese la dirección de una imagen del evento")
  ConCosto = st.selectbox("¿Es pago?", ["Si", "No"])
  Precio = "0"
  if ConCosto == "Si":
    Precio = st.text_input("Ingrese el costo")
  enviado = st.form_submit_button("Guardar todo")

  if enviado:
    st.success("¡Datos enviados al sistema!")

    fecha_dt = pd.to_datetime(Fecha_seleccionada)
    Año = fecha_dt.year
    Mes = fecha_dt.month
    Dia = fecha_dt.day
    nuevo_registro = {
        "Nombre": [Nombre],
        "Descripción": [Descripcion],
        "TipoEvento": [TipoEvento],
        "Año": [Año],
        "Mes": [Mes],
        "Dia": [Dia],
        "Horario": [Horario],
        "Latitud": [lat_elegida],
        "Longitud": [lon_elegida],
        "Distrito": [Distrito],
        "TipoPublico": [TipoPublico],
        "Contacto": [Contacto],
        "Imagen": [Imagen],
        "ConCosto": [ConCosto],
        "Precio": [Precio],
    }
    df_nuevo = pd.DataFrame(nuevo_registro)
    df_viejo = pd.read_csv("eventos.csv")
    df_actualizado = pd.concat([df_viejo, df_nuevo], ignore_index=True)
    df_actualizado.to_csv("eventos.csv", index=False)