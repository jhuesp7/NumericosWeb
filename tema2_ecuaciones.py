import streamlit as st
import numpy as np
import plotly.graph_objects as go
import sympy as sp

def render():
    st.title("Tema 2: Ecuaciones No Lineales")
    st.markdown("---")
    
    with st.expander("📖 ¿Qué es esto? (Haz clic para aprender)", expanded=True):
        st.markdown("""
        Buscamos el valor de \(x\) que hace que una ecuación sea igual a cero (la **raíz**).
        
        *   **Método de Bisección:** Es un método "lento pero seguro". Divide un intervalo a la mitad repetidamente hasta acorralar la raíz.
        *   **Método de Newton-Raphson:** Es un método "rápido pero arriesgado". Usa la derivada (la pendiente) para saltar directamente hacia la raíz.
        
        **Instrucciones:** Escribe una función (usa `**` para potencias, `sin()`, `cos()`, `exp()`), define un intervalo y presiona el botón.
        """)

    st.markdown("### ⚙️ Configura tu Función")
    
    col1, col2 = st.columns([2, 1])
    with col1:
        func_str = st.text_input("📝 **Ingresa la función f(x):**", value="x**3 - x - 2", help="Usa sintaxis de Python. Ej: x**2 - 4, sin(x), exp(x) - 3")
        st.latex(rf"f(x) = {func_str}")
    with col2:
        x_lower = st.number_input("📍 Límite inferior (a):", value=1.0, step=0.1)
        x_upper = st.number_input("📍 Límite superior (b):", value=2.0, step=0.1)
        tol = st.number_input("🎯 Tolerancia:", value=1e-5, format="%.6f", help="Qué tan exacto quieres el resultado.")

    x_sym = sp.Symbol('x')
    try:
        f_sym = sp.sympify(func_str)
        f = sp.lambdify(x_sym, f_sym, 'numpy')
        df_sym = sp.diff(f_sym, x_sym)
        df = sp.lambdify(x_sym, df_sym, 'numpy')
        
        st.markdown("### 📈 Visualización de la Función")
        st.markdown("La línea roja es el **eje X** (donde \(y=0\)). Buscamos dónde la curva azul cruza la línea roja.")
        
        x_vals = np.linspace(x_lower - 0.5, x_upper + 0.5, 400)
        y_vals = f(x_vals)
        
        fig_func = go.Figure()
        fig_func.add_trace(go.Scatter(x=x_vals, y=y_vals, mode='lines', name='f(x)', line=dict(color='#1f77b4', width=3)))
        fig_func.add_hline(y=0, line_dash="dash", line_color="red")
        fig_func.add_vrect(x0=x_lower, x1=x_upper, fillcolor="orange", opacity=0.2, layer="below", line_width=0, annotation_text="Intervalo [a, b]", annotation_position="top left")
        fig_func.update_layout(template="plotly_white", title="Función y su Intervalo", xaxis_title="x", yaxis_title="f(x)")
        st.plotly_chart(fig_func, use_container_width=True)

        if st.button("🚀 ¡Ejecutar Métodos y Comparar!", type="primary"):
            if f(x_lower) * f(x_upper) >= 0:
                st.error("❌ **Error:** Los valores de f(a) y f(b) deben tener signos opuestos. Asegúrate de que la curva cruce el eje X dentro de tu intervalo.")
            else:
                st.markdown("---")
                st.markdown("### 🏁 Resultados de la Convergencia")
                
                # Bisección
                a, b = x_lower, x_upper
                iter_bis = []
                for i in range(50):
                    c = (a + b) / 2
                    iter_bis.append(c)
                    if abs(f(c)) < tol or (b - a) / 2 < tol:
                        break
                    if f(a) * f(c) < 0: b = c
                    else: a = c
                
                # Newton
                x0 = x_upper
                iter_newton = [x0]
                for i in range(50):
                    if df(x0) == 0:
                        st.warning("⚠️ Derivada cero en Newton. El método puede fallar.")
                        break
                    x1 = x0 - f(x0) / df(x0)
                    iter_newton.append(x1)
                    if abs(x1 - x0) < tol:
                        break
                    x0 = x1

                c1, c2 = st.columns(2)
                c1.metric("Raíz por Bisección", f"{iter_bis[-1]:.6f}", f"{len(iter_bis)} iteraciones", delta_color="off")
                c2.metric("Raíz por Newton-Raphson", f"{iter_newton[-1]:.6f}", f"{len(iter_newton)} iteraciones", delta_color="off")

                st.markdown("#### 📉 Gráfico de Convergencia")
                st.markdown("Observa cómo cada método se acerca a la raíz. **¡Newton suele bajar mucho más rápido!**")
                
                fig_conv = go.Figure()
                fig_conv.add_trace(go.Scatter(y=iter_bis, mode='lines+markers', name='Bisección', line=dict(color='#ff7f0e', width=3), marker=dict(size=8)))
                fig_conv.add_trace(go.Scatter(y=iter_newton, mode='lines+markers', name='Newton', line=dict(color='#2ca02c', width=3), marker=dict(size=8)))
                fig_conv.add_hline(y=iter_bis[-1], line_dash="dot", line_color="gray", annotation_text="Raíz estimada", annotation_position="bottom right")
                
                fig_conv.update_layout(title="Historial de Iteraciones", xaxis_title="Número de Iteración", yaxis_title="Valor de la Raíz", template="plotly_white")
                st.plotly_chart(fig_conv, use_container_width=True)
                
                st.success(f"🎉 ¡Análisis completado! Ambos métodos encontraron una raíz cercana a **{iter_bis[-1]:.6f}**.")
                
    except Exception as e:
        st.error(f"❌ Ocurrió un error con la función. Revisa la sintaxis. Detalle: {e}")