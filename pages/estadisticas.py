import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# CONFIGURACIÓN DE LA PÁGINA
st.set_page_config(
    page_title="Estadísticas - Luján de Cuyo",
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

# ESTILO GENERAL Y TIPOGRAFÍAS
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Nunito:wght@800&display=swap');

/* Fondo de la página */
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
st.title("Estadísticas de Eventos - Luján de Cuyo")
st.subheader("Descubrí qué pasa en nuestra comunidad")

st.divider()


# FUNCIÓN PARA CREAR GRÁFICOS CIRCULARES
def grafico_circular(datos, titulo):

    fig, ax = plt.subplots(figsize=(7, 5))

    colores_grafico = [
        colores[i % len(colores)]
        for i in range(len(datos))
    ]

    ax.pie(
        datos.values,
        labels=datos.index,
        autopct="%1.1f%%",
        colors=colores_grafico,
        startangle=90,
        textprops={
            "color": "#755541",
            "fontsize": 11
        },
        wedgeprops={
            "edgecolor": "#FFF9F1",
            "linewidth": 2
        }
    )

    ax.set_title(
        titulo,
        color="#755541",
        fontsize=14,
        fontweight="bold",
        pad=18
    )

    fig.patch.set_facecolor("#FFF9F1")

    st.pyplot(fig, use_container_width=True)
    plt.close(fig)


# 1. EVENTOS POR DISTRITO
st.subheader("¿Dónde se realizan más eventos?")

conteo_distritos = df["Distrito"].dropna().value_counts()

grafico_circular(
    conteo_distritos,
    "Eventos por distrito"
)

st.divider()


# 2. EVENTOS SEGÚN EL TIPO DE PÚBLICO
st.subheader("¿Qué tipo de público tiene más eventos?")

conteo_tipodepublico = df["TipoPublico"].dropna().value_counts()

grafico_circular(
    conteo_tipodepublico,
    "Eventos según el público"
)

st.divider()


# 3. TIPOS DE EVENTOS
st.subheader("¿Qué tipos de eventos hay?")

conteo_tipodeevento = df["TipoEvento"].dropna().value_counts()

grafico_circular(
    conteo_tipodeevento,
    "Distribución de tipos de eventos"
)

st.divider()


# 4. CANTIDAD DE EVENTOS POR MES
st.subheader("Cantidad de eventos por mes")

conteo_eventospormes = df["Mes"].dropna().value_counts()

fig, ax = plt.subplots(figsize=(9, 5))

colores_barras = [
    colores[i % len(colores)]
    for i in range(len(conteo_eventospormes))
]

ax.bar(
    conteo_eventospormes.index.astype(str),
    conteo_eventospormes.values,
    color=colores_barras,
    edgecolor="#FFF9F1",
    linewidth=2
)

ax.set_title(
    "Eventos registrados por mes",
    color="#755541",
    fontsize=14,
    fontweight="bold"
)

ax.set_xlabel("Mes", color="#755541")
ax.set_ylabel("Cantidad de eventos", color="#755541")

ax.tick_params(
    axis="x",
    rotation=30,
    colors="#755541"
)

ax.tick_params(
    axis="y",
    colors="#755541"
)

ax.set_facecolor("#FFF9F1")
fig.patch.set_facecolor("#FFF9F1")

plt.tight_layout()

st.pyplot(fig, use_container_width=True)
plt.close(fig)

st.divider()


# 5. EVENTOS CON Y SIN COSTO
st.subheader("¿Qué eventos hay con costos?")

conteo_eventosconcostos = df["ConCosto"].dropna().value_counts()

grafico_circular(
    conteo_eventosconcostos,
    "Eventos según su costo"
)