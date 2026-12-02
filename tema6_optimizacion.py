import streamlit as st
import numpy as np
import plotly.graph_objects as go
from scipy.optimize import minimize_scalar, minimize
from sympy import symbols, sympify, lambdify

def render():
    st.title("Tema 6: Optimización Matemática")
    st.markdown("---")
    
    with st.expander("📖 ¿Qué es esto? (Haz clic para aprender)", expanded=True):
        st.markdown("""
        La optimización busca el **mejor** valor posible (mínimo o máximo) de una función. 
        *   **1D (Unidimensional):** Buscamos el punto más bajo en una curva (el fondo de un valle).
        *   **2D (Multidimensional):** Buscamos el punto más bajo en una superficie 3D (el fondo de un bol).
        """)

    tipo = st.radio("**Selecciona el tipo de optimización:**", ["1D (Unidimensional)", "2D (Multidimensional)"], horizontal=True)
    st.markdown("---")

    if tipo == "1D (Unidimensional)":
        st.subheader("📉 Optimización Unidimensional")
        col1, col2 = st.columns([3, 1])
        with col1:
            func_str = st.text_input("📝 **Ingresa la función f(x):**", value="x**2 - 4*x + 4")
            st.latex(rf"f(x) = {func_str}")
        with col2:
            st.markdown("<br>", unsafe_allow_html=True)
            st.info("💡 **Tip:** El mínimo de \(x^2 - 4x + 4\) está en \(x=2\).")
            
        if st.button("🚀 Encontrar el Mínimo", type="primary"):
            try:
                x_sym = symbols('x')
                f_sym = sympify(func_str)
                f = lambdify(x_sym, f_sym, 'numpy')
                
                res = minimize_scalar(f, method='brent')
                
                if res.success:
                    col_res1, col_res2 = st.columns(2)
                    col_res1.metric(label="Valor de X (Mínimo)", value=f"{res.x:.4f}")
                    col_res2.metric(label="Valor de f(x) en el Mínimo", value=f"{res.fun:.4f}")
                    
                    st.divider()
                    
                    x_vals = np.linspace(res.x - 10, res.x + 10, 400)
                    y_vals = f(x_vals)
                    
                    fig = go.Figure()
                    fig.add_trace(go.Scatter(x=x_vals, y=y_vals, mode='lines', name='f(x)', line=dict(color='#1f77b4', width=3)))
                    fig.add_trace(go.Scatter(x=[res.x], y=[res.fun], mode='markers+text', name='Mínimo', marker=dict(size=15, color='#d62728', symbol='star'), text=["¡Aquí está!"], textposition="top center"))
                    fig.add_vline(x=res.x, line_dash="dash", line_color="gray", annotation_text=f"x = {res.x:.2f}")
                    
                    fig.update_layout(template="plotly_white", title="Función y su Punto Mínimo", xaxis_title="x", yaxis_title="f(x)")
                    st.plotly_chart(fig, use_container_width=True)
                    st.success("✅ **Análisis completado.** El algoritmo encontró el punto más bajo de la curva.")
                else:
                    st.warning("⚠️ El algoritmo no pudo encontrar un mínimo.")
            except Exception as e:
                st.error(f"❌ **Error en la función:** {e}. Usa sintaxis válida (ej. `x**2`).")

    else:
        st.subheader("🏔️ Optimización Multidimensional (2D)")
        st.markdown("Para este ejemplo, usaremos una función de dos variables: **\(f(x, y) = x^2 + y^2\)** (un bol).")
        
        col1, col2 = st.columns(2)
        with col1:
            x0 = st.number_input("📍 **Punto inicial en X:**", value=2.0, step=0.5)
        with col2:
            y0 = st.number_input("📍 **Punto inicial en Y:**", value=-2.0, step=0.5)
            
        if st.button("🚀 Encontrar el Mínimo 3D", type="primary"):
            try:
                def f_2d(vars):
                    x_val, y_val = vars
                    return x_val**2 + y_val**2
                
                res = minimize(f_2d, [x0, y0])
                
                if res.success:
                    m1, m2, m3 = st.columns(3)
                    m1.metric(label="Valor de X", value=f"{res.x[0]:.4f}")
                    m2.metric(label="Valor de Y", value=f"{res.x[1]:.4f}")
                    m3.metric(label="Valor Mínimo f(x,y)", value=f"{res.fun:.4f}")
                    
                    st.divider()
                    st.markdown("**Puedes hacer clic y arrastrar para rotar la superficie.** Busca la esfera roja, ¡ese es el mínimo!")
                    
                    x_plot = np.linspace(-5, 5, 50)
                    y_plot = np.linspace(-5, 5, 50)
                    X, Y = np.meshgrid(x_plot, y_plot)
                    Z = X**2 + Y**2
                    
                    # Gráfico 3D mejorado con texturas y luces
                    fig = go.Figure(data=[go.Surface(
                        z=Z, x=X, y=Y, 
                        colorscale='Viridis', 
                        opacity=0.9,
                        lighting=dict(ambient=0.6, diffuse=1, fresnel=0.1, specular=1, roughness=0.1)
                    )])
                    
                    fig.add_trace(go.Scatter3d(
                        x=[res.x[0]], y=[res.x[1]], z=[res.fun], 
                        mode='markers', 
                        marker=dict(size=10, color='red', symbol='circle'),
                        name='Mínimo'
                    ))
                    
                    fig.update_layout(
                        title="Superficie 3D de la Función",
                        scene=dict(
                            xaxis_title='X',
                            yaxis_title='Y',
                            zaxis_title='f(X,Y)',
                            camera=dict(eye=dict(x=1.5, y=1.5, z=1.2)) # Ángulo de cámara
                        ),
                        template="plotly_white",
                        height=600,
                        margin=dict(l=0, r=0, b=0, t=40)
                    )
                    st.plotly_chart(fig, use_container_width=True)
                    st.success("✅ **Análisis completado.** La esfera roja marca el fondo del bol.")
                    
            except Exception as e:
                st.error(f"❌ Ocurrió un error: {e}")