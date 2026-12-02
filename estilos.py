import streamlit as st

def aplicar_estilos():
    st.markdown("""
    <style>
    /* Fuente elegante y moderna */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
        /* El fondo principal se adapta al tema de Streamlit */
    }

    /* Barra lateral (Menú) - Oscura para contraste elegante */
    [data-testid="stSidebar"] {
        background-color: #0f172a;
        border-right: none;
        box-shadow: 4px 0 15px rgba(0,0,0,0.05);
    }
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3, 
    [data-testid="stSidebar"] p, [data-testid="stSidebar"] label, [data-testid="stSidebar"] span {
        color: #f1f5f9 !important;
    }
    
    /* Títulos principales adaptables */
    h1, h2, h3 {
        color: var(--text-color);
        font-weight: 600;
    }

    /* Tarjetas de métricas (Adaptables a modo claro/oscuro) */
    [data-testid="stMetric"] {
        /* Usamos el color de fondo secundario del tema actual */
        background-color: var(--secondary-background-color); 
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        border-left: 5px solid #4f46e5; /* Borde índigo elegante */
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    [data-testid="stMetric"]:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 15px rgba(0,0,0,0.1);
    }
    
    /* Forzar que el texto de las métricas use el color del texto principal */
    [data-testid="stMetric"] label, 
    [data-testid="stMetric"] div[data-testid="stMetricValue"], 
    [data-testid="stMetric"] div[data-testid="stMetricDelta"] {
        color: var(--text-color) !important;
    }

    /* Botones */
    .stButton > button {
        background-color: #4f46e5;
        color: white;
        border-radius: 8px;
        padding: 10px 24px;
        font-weight: 600;
        border: none;
        box-shadow: 0 4px 6px rgba(79, 70, 229, 0.3);
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        background-color: #4338ca;
        box-shadow: 0 6px 8px rgba(79, 70, 229, 0.4);
        transform: scale(1.02);
    }
    
    /* Tablas de datos */
    [data-testid="stDataFrame"] {
        border-radius: 8px;
        overflow: hidden;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
    }
    </style>
    """, unsafe_allow_html=True)