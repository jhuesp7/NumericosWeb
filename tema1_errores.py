import streamlit as st
import plotly.graph_objects as go
import numpy as np

def render():
    st.title("Tema 1: Teoría de Errores")
    st.markdown("---")

    with st.expander("📖 ¿Qué es esto? (Haz clic para aprender)", expanded=True):
        st.markdown("""
        En el mundo real, cuando resolvemos problemas con computadoras, casi siempre obtenemos **aproximaciones**. 
        La **Teoría de Errores** nos sirve para medir *qué tan lejos* estamos de la verdad.
        
        *   **Valor Verdadero (\(x\)):** Es el valor exacto, el ideal.
        *   **Valor Aproximado (\(x_{aprox}\)):** Es el valor que obtuvimos al calcular.
        """)

    st.markdown("### ⚙️ Configura tus valores")
    
    col1, col2 = st.columns(2)
    with col1:
        val_real = st.number_input("🎯 **Valor Verdadero (x):**", value=100.0, step=1.0)
    with col2:
        val_aprox = st.number_input("📏 **Valor Aproximado (x_aprox):**", value=98.5, step=0.1)

    # Cálculos
    error_abs = abs(val_real - val_aprox)
    if val_real != 0:
        error_rel = error_abs / abs(val_real)
        error_pct = error_rel * 100
    else:
        error_rel = float('inf')
        error_pct = float('inf')

    st.markdown("---")
    st.markdown("### 📊 Resultados del Análisis")
    
    m1, m2, m3 = st.columns(3)
    m1.metric(label="Error Absoluto", value=f"{error_abs:.4f}")
    m2.metric(label="Error Relativo", value=f"{error_rel:.6f}" if error_rel != float('inf') else "Indefinido")
    m3.metric(label="Error Porcentual", value=f"{error_pct:.4f}%" if error_pct != float('inf') else "Indefinido")

    with st.expander("🧠 Ver las Fórmulas Matemáticas"):
        st.latex(r"Error\ Absoluto = |x - x_{aprox}|")
        st.latex(r"Error\ Relativo = \frac{|x - x_{aprox}|}{|x|}")
        st.latex(r"Error\ Porcentual = Error\ Relativo \times 100\%")

    st.markdown("---")
    st.markdown("### 📉 Visualización en la Recta Numérica")
    st.markdown("El punto **Verde** es el valor real. El punto **Rojo** es tu aproximación.")

    fig1 = go.Figure()
    fig1.add_trace(go.Scatter(x=[val_real], y=[0], mode='markers+text', name='Valor Real', marker=dict(size=20, color='#2ca02c', symbol='circle', line=dict(width=2, color='white')), text=["Real"], textposition="top center"))
    fig1.add_trace(go.Scatter(x=[val_aprox], y=[0], mode='markers+text', name='Aproximación', marker=dict(size=20, color='#d62728', symbol='circle', line=dict(width=2, color='white')), text=["Aprox"], textposition="bottom center"))
    fig1.add_trace(go.Scatter(x=[val_aprox, val_real], y=[0, 0], mode='lines', line=dict(color='#7f7f7f', width=4, dash='dot'), showlegend=False))
    
    fig1.update_layout(title="Ubicación en la Recta Numérica", yaxis=dict(showticklabels=False, range=[-1, 1]), template="plotly_white", height=300, margin=dict(l=0, r=0, t=30, b=0))
    st.plotly_chart(fig1, use_container_width=True)

    st.markdown("### 📊 Comparación de la Magnitud")
    fig2 = go.Figure(data=[
        go.Bar(name='Error Absoluto', x=['Error Absoluto'], y=[error_abs], marker_color='#ff7f0e', text=[f"{error_abs:.4f}"], textposition='auto'),
        go.Bar(name='Error Porcentual (%)', x=['Error Porcentual (%)'], y=[error_pct if error_pct != float('inf') else 0], marker_color='#9467bd', text=[f"{error_pct:.2f}%"], textposition='auto')
    ])
    fig2.update_layout(title="Magnitud de los Errores", template="plotly_white", showlegend=False, yaxis_title="Magnitud")
    st.plotly_chart(fig2, use_container_width=True)

    st.info(f"💡 **Conclusión:** Al usar el valor **{val_aprox}** en lugar del valor real **{val_real}**, estás cometiendo un error del **{error_pct:.2f}%**.")