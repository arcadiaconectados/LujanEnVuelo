import streamlit as st
import folium
import pandas as pd
from streamlit_folium import st_folium

# CONFIGURACIÓN DE LA PÁGINA
st.set_page_config(
    page_title="Mapa de eventos - Luján de Cuyo",
    page_icon="logo.jpg",
    layout="wide"
)

# PALETA DE COLORES
colores = [
    "#F2C6A8",  # Durazno
    "#EDA34D",  # Naranja
    "#F5E58B",  # Amarillo
    "#C8D18A",  # Verde lima
    "#9FB47A"   # Verde salvia
]

# ESTILOS Y TIPOGRAFÍAS
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Nunito:wght@800&display=swap');

/* Fondo */
.stApp {
    background-color: #FFF9F1;
}

/* Título principal: Fraunces */
h1 {
    font-family: 'Fraunces', serif !important;
    color: #755541 !important;
    font-weight: 700 !important;
}

/* Subtítulos: Nunito ExtraBold */
h2, h3 {
    font-family: 'Nunito', sans-serif !important;
    font-weight: 800 !important;
    color: #8C684C !important;
}

/* Textos generales */
p {
    color: #75614F;
}

/* Separadores */
hr {
    border-color: #EAD9C8;
}

</style>
""", unsafe_allow_html=True)


# CARGAR ARCHIVO CSV
df = pd.read_csv("eventos.csv")


# TÍTULO PRINCIPAL
st.title("Mapa de eventos en Luján de Cuyo")

# SUBTÍTULO
st.subheader("Buscá tu evento favorito en el mapa")

st.divider()


# CREAR MAPA
mapa_ubicacion = folium.Map(
    location=[-33.03914, -68.87999],
    zoom_start=12,
    tiles="OpenStreetMap"
)


# AGREGAR MARCADORES DE EVENTOS
for i, evento in df.iterrows():

    if pd.notna(evento["Latitud"]) and pd.notna(evento["Longitud"]):

        folium.CircleMarker(
            location=[
                float(evento["Latitud"]),
                float(evento["Longitud"])
            ],
            radius=9,
            color="#755541",
            weight=2,
            fill=True,
            fill_color=colores[i % len(colores)],
            fill_opacity=0.95,
            popup=folium.Popup(
                str(evento["Nombre"]),
                max_width=250
            ),
            tooltip=str(evento["Nombre"])
        ).add_to(mapa_ubicacion)


# MOSTRAR MAPA
datos_mapa = st_folium(
    mapa_ubicacion,
    width=None,
    height=500,
    use_container_width=True
)