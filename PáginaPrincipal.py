import streamlit as st

# 1. Configuración de página (debe ser la primera instrucción de Streamlit)
st.set_page_config(
    page_title="Luján en Vuelo",
    page_icon="logo.jpg",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Definición de la función para el Inicio (SIEMPRE antes de llamarla en st.Page)
def mostrar_inicio():
    st.markdown('<h1 class="main-title">Luján en vuelo</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-title">Donde la cultura se junta a volar...</p>', unsafe_allow_html=True)
    st.image("logo-gif.gif", use_container_width=True)

# 3. Definición de las páginas y la navegación
pagina_inicio = st.Page(mostrar_inicio, title="Página Principal", icon="🍷", default=True)
pagina_stats = st.Page("pages/estadisticas.py", title="Estadísticas", icon="📊")
pagina_eventos = st.Page("pages/eventos.py", title="Eventos", icon="📅")
pagina_form = st.Page("pages/formulario.py", title="Formulario", icon="📝")
pagina_mapa = st.Page("pages/mapa.py", title="Mapa", icon="🗺️")

pg = st.navigation([pagina_inicio, pagina_stats, pagina_eventos, pagina_form, pagina_mapa])

# 4. Estilos CSS personalizados
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Nunito:wght@400;700;800&display=swap');

.stApp, [data-testid="stHeader"] {
    background-color: #FFF9F1;
}

[data-testid="stSidebar"] {
    background-color: #F6ECE0;
    border-right: 1px solid #EAD9C8;
}

h1, .main-title {
    font-family: 'Fraunces', serif !important;
    font-size: 4.2rem !important;
    line-height: 1.1 !important;
    color: #755541 !important;
    font-weight: 700 !important;
    margin-bottom: 0.4rem !important;
}

.sub-title {
    font-family: 'Nunito', sans-serif !important;
    font-size: 1.35rem !important;
    color: #8C684C !important;
    margin-bottom: 1.5rem !important;
}

h2, h3 {
    font-family: 'Nunito', sans-serif !important;
    font-weight: 800 !important;
    color: #8C684C !important;
}

p {
    font-family: 'Nunito', sans-serif;
    color: #75614F;
}

[data-testid="stImage"] img {
    border-radius: 16px;
    box-shadow: 0 4px 12px rgba(117, 85, 65, 0.1);
}

hr {
    border-color: #EAD9C8;
}
</style>
""", unsafe_allow_html=True)

# 5. Ejecutar la vista seleccionada
pg.run()