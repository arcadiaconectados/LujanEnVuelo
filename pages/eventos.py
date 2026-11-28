from os import write
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Eventos - Luján de Cuyo", page_icon="logo.jpg", layout="wide"
)

# Paleta Peachy Key Lime Pie
colores = [
    "#F2C6A8",  # Durazno (para tarjetas)
    "#EDA34D",  # Naranja (para bordes)
    "#F5E58B",  # Amarillo
    "#C8D18A",  # Verde lima
    "#9FB47A",  # Verde salvia
]

# Importación de fuentes de Google Fonts y estilos CSS forzados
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

st.title("Eventos")

df_eventos = pd.read_csv("eventos.csv")

# Sidebar de filtros
st.sidebar.header("Filtros")
lista_tipos = ["Todos"] + sorted(
    df_eventos["TipoEvento"].dropna().unique().tolist()
)
lista_distrito = ["Todos"] + sorted(
    df_eventos["Distrito"].dropna().unique().tolist()
)
lista_publicos = ["Todos"] + sorted(
    df_eventos["TipoPublico"].dropna().unique().tolist()
)
lista_costos = ["Todos", "Si", "No"]

filtro_tipo = st.sidebar.selectbox("Tipo de Evento", lista_tipos)
filtro_distrito = st.sidebar.selectbox("Distrito", lista_distrito)
filtro_publico = st.sidebar.selectbox("Tipo de Publico", lista_publicos)
filtro_costo = st.sidebar.selectbox("¿Tiene costo?", lista_costos)

# Aplicar filtros
df_filtrado = df_eventos.copy()
if filtro_tipo != "Todos":
  df_filtrado = df_filtrado[df_filtrado["TipoEvento"] == filtro_tipo]
if filtro_distrito != "Todos":
  df_filtrado = df_filtrado[df_filtrado["Distrito"] == filtro_distrito]
if filtro_publico != "Todos":
  df_filtrado = df_filtrado[df_filtrado["TipoPublico"] == filtro_publico]
if filtro_costo != "Todos":
  df_filtrado = df_filtrado[df_filtrado["ConCosto"] == filtro_costo]

df_filtrado = df_filtrado.reset_index(drop=True)
st.caption(f"Mostrando {len(df_filtrado)} evento(s)")

if df_filtrado.empty:
  st.info("No se encontraron eventos con los filtros seleccionados.")
else:
  col1, col2 = st.columns(2)
  for indice, fila in df_filtrado.iterrows():
    columna_actual = col1 if indice % 2 == 0 else col2
    with columna_actual:
      with st.container(border=True, key=f"tarjeta_evento_{indice}"):
        if pd.notna(fila["Imagen"]) and str(fila["Imagen"]).strip() != "":
          st.image(fila["Imagen"], use_container_width=True)
        st.subheader(fila["Nombre"])
        st.write(f"{fila['TipoEvento']}")
        st.write(fila["Descripción"])
        st.write(
            f"Cuándo: {fila['Dia']}/{fila['Mes']}/{fila['Año']} a las"
            f" {fila['Horario']}"
        )
        st.write(f"Dónde: {fila['Distrito']}")
        st.write(f"Para: {fila['TipoPublico']}")

        # Campo Contacto agregado
        if (
            "Contacto" in fila
            and pd.notna(fila["Contacto"])
            and str(fila["Contacto"]).strip() != ""
        ):
          st.write(f"Contacto: {fila['Contacto']}")

        if fila["ConCosto"] == "Si":
          st.write(f"Costo: {fila['Precio']}")
        else:
          st.write("Gratuito")