import streamlit as st
import numpy as np
import scipy.linalg as la
import pandas as pd
import plotly.graph_objects as go

def render():
    st.title("Tema 4: Métodos Matriciales")
    st.markdown("---")
    
    # Pestañas para cubrir todo el temario del Tema 4
    tab_teoria, tab_operaciones, tab_lu, tab_inversa = st.tabs([
        "📖 Tipos de Matrices", 
        "➕ Operaciones con Matrices", 
        "📦 Descomposición LU", 
        "🔄 Matriz Inversa"
    ])

    # --- PESTAÑA 1: TIPOS DE MATRICES ---
    with tab_teoria:
        st.header("Tipos de Matrices")
        st.markdown("""
        En métodos numéricos, hay matrices con propiedades especiales que facilitan los cálculos:
        *   **Matriz Cuadrada:** Tiene el mismo número de filas y columnas.
        *   **Matriz Identidad (I):** Tiene 1s en la diagonal y 0s en el resto. (A * I = A).
        *   **Matriz Diagonal:** Todos sus elementos son 0 excepto los de la diagonal principal.
        *   **Matriz Triangular Superior:** Todos los elementos debajo de la diagonal son 0.
        *   **Matriz Triangular Inferior:** Todos los elementos arriba de la diagonal son 0.
        *   **Matriz Simétrica:** Es igual a su transpuesta (A = Aᵀ).
        """)
        st.info("💡 La Descomposición LU busca convertir una matriz en una Triangular Inferior (L) y una Triangular Superior (U).")

    # --- PESTAÑA 2: OPERACIONES ---
    with tab_operaciones:
        st.header("Operaciones Básicas")
        st.markdown("La **Multiplicación** de matrices no es elemento por elemento. Se multiplican las filas de la primera por las columnas de la segunda.")
        
        c1, c2 = st.columns(2)
        with c1:
            st.write("**Matriz A (2x2):**")
            a11 = st.number_input("A[1,1]", value=1.0, key="a11")
            a12 = st.number_input("A[1,2]", value=2.0, key="a12")
            a21 = st.number_input("A[2,1]", value=3.0, key="a21")
            a22 = st.number_input("A[2,2]", value=4.0, key="a22")
            A = np.array([[a11, a12], [a21, a22]])
            
        with c2:
            st.write("**Matriz B (2x2):**")
            b11 = st.number_input("B[1,1]", value=2.0, key="b11")
            b12 = st.number_input("B[1,2]", value=0.0, key="b12")
            b21 = st.number_input("B[2,1]", value=1.0, key="b21")
            b22 = st.number_input("B[2,2]", value=3.0, key="b22")
            B = np.array([[b11, b12], [b21, b22]])
            
        st.markdown("### Resultados:")
        col_res1, col_res2, col_res3 = st.columns(3)
        with col_res1:
            st.write("**Suma (A + B)**")
            st.dataframe(pd.DataFrame(A + B), use_container_width=True)
        with col_res2:
            st.write("**Multiplicación (A @ B)**")
            st.dataframe(pd.DataFrame(np.dot(A, B)), use_container_width=True)
        with col_res3:
            st.write("**Transpuesta de A (Aᵀ)**")
            st.dataframe(pd.DataFrame(A.T), use_container_width=True)

    # Función auxiliar para pedir matriz
    def input_matriz(key_prefix):
        n = st.number_input("Tamaño de la matriz (n x n):", min_value=2, max_value=5, value=3, key=f"{key_prefix}_n")
        cols = st.columns(n)
        M = np.zeros((n, n))
        for i in range(n):
            for j in range(n):
                val = cols[j].number_input(f"F{i+1}, C{j+1}", value=1.0 if i==j else 0.0, key=f"{key_prefix}_{i}_{j}", label_visibility="collapsed")
                M[i, j] = val
        return M, n

    # --- PESTAÑA 3: LU ---
    with tab_lu:
        st.header("Descomposición LU (A = P @ L @ U)")
        st.markdown("Divide la matriz en una **L** (triangular inferior) y una **U** (triangular superior).")
        A_lu, n_lu = input_matriz("lu")
        
        if st.button("Calcular LU", type="primary", key="btn_lu"):
            P, L, U = la.lu(A_lu)
            c1, c2, c3 = st.columns(3)
            with c1:
                st.write("**P (Permutación)**")
                st.dataframe(pd.DataFrame(P).round(2).style.background_gradient(cmap='Blues'), use_container_width=True)
            with c2:
                st.write("**L (Inferior)**")
                st.dataframe(pd.DataFrame(L).round(2).style.background_gradient(cmap='Oranges'), use_container_width=True)
            with c3:
                st.write("**U (Superior)**")
                st.dataframe(pd.DataFrame(U).round(2).style.background_gradient(cmap='Greens'), use_container_width=True)

    # --- PESTAÑA 4: INVERSA ---
    with tab_inversa:
        st.header("Matriz Inversa (A⁻¹)")
        st.markdown("Calcula la inversa y verifica que A * A⁻¹ = I.")
        A_inv, n_inv = input_matriz("inv")
        
        if st.button("Calcular Inversa", type="primary", key="btn_inv"):
            try:
                inv = la.inv(A_inv)
                st.write("**Matriz Inversa:**")
                st.dataframe(pd.DataFrame(inv).round(4).style.background_gradient(cmap='Purples'), use_container_width=True)
                
                with st.expander("✅ Verificación (A * A⁻¹ = Identidad)"):
                    I = np.round(np.dot(A_inv, inv), 4)
                    st.dataframe(pd.DataFrame(I), use_container_width=True)
            except la.LinAlgError:
                st.error("❌ La matriz es singular (determinante 0), no tiene inversa.")