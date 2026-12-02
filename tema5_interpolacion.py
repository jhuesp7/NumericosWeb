import streamlit as st
import numpy as np
import plotly.graph_objects as go
import pandas as pd

def newton_divided_difference(x, y):
    n = len(x)
    coef = np.zeros([n, n])
    coef[:, 0] = y
    for j in range(1, n):
        for i in range(n - j):
            coef[i][j] = (coef[i+1][j-1] - coef[i][j-1]) / (x[i+j] - x[i])
    return coef[0, :], coef

def newton_eval(coef, x_data, x):
    n = len(x_data) - 1
    p = coef[n]
    for k in range(1, n + 1):
        p = coef[n - k] + (x - x_data[n - k]) * p
    return p

def render():
    st.title("Tema 5: Interpolación Polinomial")
    st.markdown("---")
    
    with st.expander("📖 ¿Qué es esto? (Haz clic para aprender)", expanded=True):
        st.markdown("""
        La **interpolación** encuentra una función matemática que pasa exactamente por todos tus puntos de datos.
        El **Método de Newton** construye este polinomio paso a paso usando **Diferencias Divididas**.
        
        **Instrucciones:** Introduce tus pares de datos (X, Y) separados por comas. La página calculará el polinomio y dibujará la curva.
        """)

    st.markdown("### ⚙️ Ingresa tus Datos")
    col1, col2 = st.columns(2)
    with col1:
        x_str = st.text_input("📌 **Coordenadas X:**", "0, 1, 2, 3", help="Ejemplo: 1, 2, 3.5, 4")
    with col2:
        y_str = st.text_input("📌 **Coordenadas Y:**", "1, 2, 0, 5", help="Debe tener la misma cantidad de números que X")
    
    try:
        x_data = np.array([float(i.strip()) for i in x_str.split(",")])
        y_data = np.array([float(i.strip()) for i in y_str.split(",")])
        
        if len(x_data) != len(y_data):
            st.error("❌ **Error:** La cantidad de valores en X y en Y debe ser la misma.")
            return
        if len(x_data) < 2:
            st.warning("⚠️ Necesitas al menos 2 puntos para interpolar.")
            return
        if len(set(x_data)) != len(x_data):
            st.error("❌ **Error:** No puede haber valores de X repetidos.")
            return

        st.markdown("---")
        st.markdown("### 📊 Resultados del Análisis")
        
        coef, tabla = newton_divided_difference(x_data, y_data)
        
        st.subheader("1️⃣ Polinomio de Newton")
        poly_str = f"\(P(x) = {coef[0]:.4f}"
        for i in range(1, len(coef)):
            if i == 1:
                poly_str += f" + ({coef[1]:.4f})(x - {x_data[0]:.4f})"
            else:
                poly_str += f" + ({coef[i]:.4f})"
                for j in range(i):
                    poly_str += f"(x - {x_data[j]:.4f})"
        poly_str += "\)"
        st.latex(poly_str)

        with st.expander("🔍 Ver Tabla de Diferencias Divididas"):
            df_tabla = pd.DataFrame(tabla)
            df_tabla.columns = [f"Orden {i}" for i in range(len(x_data))]
            st.dataframe(df_tabla.round(4), use_container_width=True)

        st.divider()
        st.subheader("2️⃣ Evaluar la Curva")
        x_eval = st.number_input("📍 **Valor de X a evaluar:**", value=float(x_data[0]), step=0.1)
        y_eval = newton_eval(coef, x_data, x_eval)
        st.info(f"💡 Según el polinomio, cuando **X = {x_eval:.2f}**, **Y = {y_eval:.4f}**")

        st.divider()
        st.subheader("3️⃣ Visualización de la Curva")
        
        x_plot = np.linspace(min(x_data) - 0.5, max(x_data) + 0.5, 300)
        y_plot = newton_eval(coef, x_data, x_plot)
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x_plot, y=y_plot, mode='lines', name='Polinomio de Newton', line=dict(color='#17becf', width=4, shape='spline')))
        fig.add_trace(go.Scatter(x=x_data, y=y_data, mode='markers', name='Datos Reales', marker=dict(size=12, color='#d62728', symbol='circle', line=dict(width=2, color='white'))))
        
        if x_eval not in x_data:
            fig.add_trace(go.Scatter(x=[x_eval], y=[y_eval], mode='markers+text', name='Punto Evaluado', marker=dict(size=15, color='#2ca02c', symbol='star'), text=["Evaluado"], textposition="top center"))

        fig.update_layout(title="Curva de Interpolación", xaxis_title="X", yaxis_title="Y (P(x))", template="plotly_white", hovermode="x unified")
        st.plotly_chart(fig, use_container_width=True)

        st.success("✅ **Análisis completado.** El polinomio pasa exactamente por todos los puntos.")

    except ValueError:
        st.error("❌ **Error de formato:** Asegúrate de ingresar solo números separados por comas.")
    except Exception as e:
        st.error(f"❌ Ocurrió un error inesperado: {e}")