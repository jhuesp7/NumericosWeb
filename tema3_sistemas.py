import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go

def gauss_eliminacion(A, b):
    n = len(b)
    M = np.hstack([A.astype(float), b.reshape(-1, 1).astype(float)])
    pasos = [M.copy()]
    operaciones = []
    
    for i in range(n):
        if M[i, i] == 0:
            for k in range(i+1, n):
                if M[k, i] != 0:
                    M[[i, k]] = M[[k, i]]
                    operaciones.append(f"Intercambiar F{i+1} con F{k+1}")
                    pasos.append(M.copy())
                    break
        pivot = M[i, i]
        if pivot == 0:
            return None, pasos, operaciones
            
        for j in range(i+1, n):
            factor = M[j, i] / M[i, i]
            if factor != 0:
                M[j] = M[j] - factor * M[i]
                operaciones.append(f"F{j+1} = F{j+1} - ({factor:.2f}) * F{i+1}")
                pasos.append(M.copy())
                
    x = np.zeros(n)
    for i in range(n-1, -1, -1):
        x[i] = (M[i, -1] - np.dot(M[i, i+1:n], x[i+1:n])) / M[i, i]
    return x, pasos, operaciones

def gauss_jordan_paso_a_paso(A, b):
    n = len(b)
    M = np.hstack([A.astype(float), b.reshape(-1, 1).astype(float)])
    pasos = [M.copy()]
    operaciones = []
    
    for i in range(n):
        if M[i, i] == 0:
            for k in range(i+1, n):
                if M[k, i] != 0:
                    M[[i, k]] = M[[k, i]]
                    operaciones.append(f"Intercambiar F{i+1} con F{k+1}")
                    pasos.append(M.copy())
                    break
        pivot = M[i, i]
        if pivot == 0:
            return None, pasos, operaciones
            
        if pivot != 1:
            M[i] = M[i] / pivot
            operaciones.append(f"F{i+1} = F{i+1} / {pivot:.2f}")
            pasos.append(M.copy())
        
        for j in range(n):
            if i != j:
                factor = M[j, i]
                if factor != 0:
                    M[j] = M[j] - factor * M[i]
                    operaciones.append(f"F{j+1} = F{j+1} - ({factor:.2f}) * F{i+1}")
                    pasos.append(M.copy())
                    
    return M[:, -1], pasos, operaciones

def render():
    st.title("Tema 3: Sistemas de Ecuaciones")
    st.markdown("---")
    
    with st.expander("📖 ¿Qué es esto? (Haz clic para aprender)", expanded=True):
        st.markdown("""
        *   **Método de Gauss:** Transforma la matriz en una **triangular superior** (ceros debajo de la diagonal) y luego usa sustitución hacia atrás.
        *   **Método de Gauss-Jordán:** Transforma la matriz en la **Identidad**. La solución aparece directamente en la última columna.
        """)

    st.markdown("### ⚙️ Configura tu Sistema")
    n = st.number_input("📏 **Tamaño del sistema:**", min_value=2, max_value=5, value=3)
    metodo = st.radio("**Selecciona el Método:**", ["Método de Gauss (Triangular)", "Método de Gauss-Jordán (Identidad)"], horizontal=True)
    
    st.markdown("#### 📝 Ingresa los coeficientes [A|b]:")
    cols = st.columns(n + 1)
    A = np.zeros((n, n))
    b = np.zeros(n)
    
    for i in range(n):
        for j in range(n + 1):
            label = f"x_{j+1}" if j < n else "= b"
            val = cols[j].number_input(f"F{i+1} {label}", value=1.0 if i==j else 0.0, key=f"m3_{i}_{j}", label_visibility="visible")
            if j < n: A[i, j] = val
            else: b[i] = val

    if st.button("🚀 Resolver Sistema", type="primary"):
        try:
            if "Gauss-Jordán" in metodo:
                sol, pasos, operaciones = gauss_jordan_paso_a_paso(A, b)
            else:
                sol, pasos, operaciones = gauss_eliminacion(A, b)
            
            if sol is None:
                st.error("❌ **Sistema Singular:** No tiene solución única.")
            else:
                st.markdown("### 🎉 Solución Encontrada")
                sol_cols = st.columns(n)
                for i, val in enumerate(sol):
                    sol_cols[i].metric(label=f"x_{i+1}", value=f"{val:.4f}")
                
                st.divider()
                st.markdown("### 👣 Paso a Paso")
                with st.expander("🔍 Ver operaciones realizadas", expanded=True):
                    for idx, (mat, op) in enumerate(zip(pasos, [""] + operaciones)):
                        if idx > 0:
                            st.info(f"**Paso {idx}:** {op}")
                        df = pd.DataFrame(mat).round(4)
                        df.columns = [f"x_{i+1}" for i in range(n)] + ["Resultado"]
                        st.dataframe(df, use_container_width=True)

                if n == 2:
                    st.markdown("### 📈 Visualización Geométrica")
                    x_vals = np.linspace(sol[0] - 5, sol[0] + 5, 100)
                    fig = go.Figure()
                    if A[0,1] != 0:
                        fig.add_trace(go.Scatter(x=x_vals, y=(b[0] - A[0,0]*x_vals)/A[0,1], mode='lines', name='Ec. 1'))
                    if A[1,1] != 0:
                        fig.add_trace(go.Scatter(x=x_vals, y=(b[1] - A[1,0]*x_vals)/A[1,1], mode='lines', name='Ec. 2'))
                    fig.add_trace(go.Scatter(x=[sol[0]], y=[sol[1]], mode='markers', name='Solución', marker=dict(size=15, color='red', symbol='x')))
                    fig.update_layout(template="plotly_white", title="Intersección de Rectas")
                    st.plotly_chart(fig, use_container_width=True)

        except Exception as e:
            st.error(f"❌ Error: {e}")