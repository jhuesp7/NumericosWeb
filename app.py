import streamlit as st
import estilos

# Configuración de la página
st.set_page_config(
    page_title="Métodos Numéricos - Pro",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Aplicamos los estilos globales (el archivo estilos.py)
estilos.aplicar_estilos()

# Menú lateral (Limpio, sin reloj ni texto extra)
with st.sidebar:
    st.markdown("### Navegación")
    st.markdown("Selecciona un módulo:")
    
    tema = st.radio(
        "",
        [
            "Inicio",
            "Tema 1: Teoría de Errores",
            "Tema 2: Ecuaciones No Lineales",
            "Tema 3: Sistemas de Ecuaciones",
            "Tema 4: Métodos Matriciales",
            "Tema 5: Interpolación Polinomial",
            "Tema 6: Optimización"
        ]
    )

# Lógica de navegación
if tema == "Inicio":
    # Página de inicio con HTML/CSS animado y profesional
    st.markdown("""
    <style>
    .hero-section {
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
        padding: 50px 30px;
        border-radius: 16px;
        color: white;
        text-align: center;
        box-shadow: 0 10px 25px rgba(79, 70, 229, 0.3);
        margin-bottom: 40px;
        animation: fadeInDown 0.8s ease-out;
    }
    .hero-section h1 { 
        color: white !important; 
        font-size: 2.8rem; 
        font-weight: 700; 
        margin-bottom: 15px;
        letter-spacing: 1px;
    }
    .hero-section p { 
        font-size: 1.2rem; 
        color: #e0e7ff; 
        font-weight: 300;
    }
    
    .card-container { 
        display: flex; 
        flex-wrap: wrap; 
        gap: 25px; 
        justify-content: center;
        animation: fadeInUp 1s ease-out;
    }
    .info-card {
        background: white;
        border-radius: 12px;
        padding: 30px;
        width: 320px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        border-top: 4px solid #4f46e5;
        text-align: left;
    }
    .info-card:hover { 
        transform: translateY(-8px); 
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04); 
    }
    .info-card h3 { 
        color: #1e293b; 
        font-size: 1.3rem; 
        margin-bottom: 12px; 
        font-weight: 600;
    }
    .info-card p { 
        color: #64748b; 
        font-size: 1rem; 
        line-height: 1.6; 
    }
    
    /* Animaciones */
    @keyframes fadeInDown {
        from { opacity: 0; transform: translateY(-20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    </style>

    <div class="hero-section">
        <h1>Laboratorio de Métodos Numéricos</h1>
        <p>Plataforma interactiva de análisis y visualización de algoritmos computacionales.</p>
    </div>

    <h3 style="text-align: center; color: #334155; font-weight: 600; margin-bottom: 30px;">Capacidades del Sistema</h3>

    <div class="card-container">
        <div class="info-card">
            <h3>Visualización</h3>
            <p>Gráficos vectoriales y de superficie interactivos que facilitan la interpretación geométrica de los métodos.</p>
        </div>
        <div class="info-card">
            <h3>Cómputo</h3>
            <p>Resolución de sistemas, matrices e interpolaciones mediante librerías de alto rendimiento.</p>
        </div>
        <div class="info-card">
            <h3>Fundamento Teórico</h3>
            <p>Documentación integrada sobre la formulación matemática y el funcionamiento de cada algoritmo.</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

elif "Tema 1" in tema:
    import tema1_errores
    tema1_errores.render()
elif "Tema 2" in tema:
    import tema2_ecuaciones
    tema2_ecuaciones.render()
elif "Tema 3" in tema:
    import tema3_sistemas
    tema3_sistemas.render()
elif "Tema 4" in tema:
    import tema4_matrices
    tema4_matrices.render()
elif "Tema 5" in tema:
    import tema5_interpolacion
    tema5_interpolacion.render()
elif "Tema 6" in tema:
    import tema6_optimizacion
    tema6_optimizacion.render()