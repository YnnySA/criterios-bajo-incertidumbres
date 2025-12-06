import streamlit as st
import numpy as np
import pandas as pd

# Configuración de la página
st.set_page_config(
    page_title="Teoría de las Decisiones - Bajo Incertidumbre",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilos personalizados
st.markdown("""
<style>
.main-header {
    font-size: 32px !important;
    font-weight: bold;
    color: #5260c9ff;
    text-align: center;
    margin-bottom: 30px;
}
.subheader {
    font-size: 24px !important;
    font-weight: bold;
    color: #414249;
    margin-top: 30px;
    margin-bottom: 20px;
}
.equation {
    font-size: 18px;
    text-align: center;
    margin: 20px 0;
}
.explanation {
    background-color: #f0f2f6;
    padding: 15px;
    border-radius: 10px;
    margin: 15px 0;
}
.method-title {
    font-weight: bold;
    color: #5260c9ff;
    font-size: 20px;
}
.stDataFrame {
    margin: 10px 0;
}
</style>
""", unsafe_allow_html=True)

# Título principal
st.markdown('<div class="main-header">Teoría de las Decisiones - Bajo Incertidumbre</div>', unsafe_allow_html=True)

# Barra lateral
with st.sidebar:
    st.header("Configuración")
    
    # Selección de criterio
    metodo = st.selectbox(
        "Seleccione un criterio:",
        ("Introducción", "Laplace", "Maximin/Minimax", "Savage (Arrepentimiento)", "Hurwicz (Optimismo)")
    )
    
    st.divider()
    
    # Información sobre el método seleccionado
    if metodo != "Introducción":
        st.subheader("Sobre este método")
        if metodo == "Laplace":
            st.markdown("""
            <div class="explanation">
            <p class="method-title">Criterio de Laplace</p>
            <p>El criterio de Laplace se basa en el principio de razón insuficiente: 
            todos los estados de la naturaleza se consideran igualmente probables.</p>
            </div>
            """, unsafe_allow_html=True)
            
        elif metodo == "Maximin/Minimax":
            st.markdown("""
            <div class="explanation">
            <p class="method-title">Criterio Maximin/Minimax</p>
            <p>Este es un criterio pesimista que selecciona la mejor de las peores situaciones posibles.</p>
            </div>
            """, unsafe_allow_html=True)
            
        elif metodo == "Savage (Arrepentimiento)":
            st.markdown("""
            <div class="explanation">
            <p class="method-title">Criterio de Savage</p>
            <p>Utiliza una matriz de arrepentimientos (también llamada matriz de pérdidas de oportunidad).</p>
            </div>
            """, unsafe_allow_html=True)
            
        elif metodo == "Hurwicz (Optimismo)":
            st.markdown("""
            <div class="explanation">
            <p class="method-title">Criterio de Hurwicz</p>
            <p>Combina los criterios optimista y pesimista mediante un coeficiente de optimismo α (alfa).</p>
            </div>
            """, unsafe_allow_html=True)

# Contenido principal
if metodo == "Introducción":
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown('<div class="subheader">Introducción a la Toma de Decisiones bajo Incertidumbre</div>', unsafe_allow_html=True)
        
        st.markdown("""
        La toma de decisiones bajo incertidumbre se refiere a situaciones donde el decisor no conoce 
        las probabilidades de ocurrencia de los diferentes estados de la naturaleza. 
        
        Para resolver este tipo de problemas, utilizamos una **matriz de pagos** que representa los 
        resultados (ganancias o pérdidas) para cada combinación de alternativa y estado de la naturaleza.
        
        ### Tipos de Matrices
        
        - **Matriz de Ganancias**: Valores más altos son preferibles (utilidades, ingresos, beneficios)
        - **Matriz de Costos**: Valores más bajos son preferibles (costos, gastos, pérdidas)
        
        Esta distinción es crucial para la correcta aplicación de los criterios de decisión.
        """)
    
    with col2:
        st.image("metodo-arbol-decision-1200x675.jpg", 
                 caption="Árbol de Decisión", width=350)

# Formulario para entrada de datos
st.markdown('<div class="subheader">Configuración de la Matriz de Pagos</div>', unsafe_allow_html=True)

# Inicializar estado de la sesión
if 'matriz_creada' not in st.session_state:
    st.session_state.matriz_creada = False
    
if 'matriz_pagos' not in st.session_state:
    st.session_state.matriz_pagos = None
    
if 'es_ganancia' not in st.session_state:
    st.session_state.es_ganancia = True

# Formulario para definir dimensiones de la matriz
col_dims1, col_dims2, col_dims3 = st.columns(3)

with col_dims1:
    num_alternativas = st.number_input("Número de alternativas:", min_value=1, max_value=10, value=3, step=1)

with col_dims2:
    num_estados = st.number_input("Número de estados de la naturaleza:", min_value=1, max_value=10, value=3, step=1)

with col_dims3:
    tipo_matriz = st.radio("Tipo de matriz:", options=["Ganancias", "Costos"], index=0)
    es_ganancia = (tipo_matriz == "Ganancias")
    st.session_state.es_ganancia = es_ganancia

# Botón para crear la matriz
if st.button("Crear Matriz"):
    st.session_state.matriz_creada = True
    # Inicializar la matriz con ceros
    st.session_state.matriz_pagos = np.zeros((num_alternativas, num_estados))

# Mostrar formulario para ingresar valores si la matriz ha sido creada
if st.session_state.matriz_creada:
    st.markdown('<div class="subheader">Ingrese los valores de la Matriz de Pagos</div>', unsafe_allow_html=True)
    
    # Tabla editable mejorada
    columnas = [f"Estado {j+1}" for j in range(num_estados)]
    indices = [f"Alternativa {i+1}" for i in range(num_alternativas)]
    
    df_pagos = pd.DataFrame(
        st.session_state.matriz_pagos, 
        columns=columnas, 
        index=indices
    )
        
    # Crear un contenedor para la tabla
    table_container = st.container()
    
    with table_container:
        edited_df = st.data_editor(
            df_pagos,
            use_container_width=True,
            key="matriz_editor",
            num_rows="fixed"
        )
    
    # Botón de confirmación separado
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("💾 Guardar cambios en la matriz", type="primary"):
            st.session_state.matriz_pagos = edited_df.values
            st.success("Matriz guardada exitosamente!")
            st.rerun()
    

# Mostrar resultados según el método seleccionado
if st.session_state.matriz_creada and st.session_state.matriz_pagos is not None:
    matriz_pagos = st.session_state.matriz_pagos
    es_ganancia = st.session_state.es_ganancia
    
    # Crear nombres para columnas y filas
    columnas = [f"Estado {j+1}" for j in range(matriz_pagos.shape[1])]
    indices = [f"Alternativa {i+1}" for i in range(matriz_pagos.shape[0])]
    
    if metodo == "Laplace":
        st.markdown('<div class="subheader">Criterio de Laplace</div>', unsafe_allow_html=True)
        
        st.markdown("""
        El criterio de Laplace se basa en el principio de razón insuficiente: todos los estados 
        de la naturaleza se consideran igualmente probables.
        
        Fórmula matemática:
        """)
        
        st.latex(r"E(a_i) = \frac{1}{n} \sum_{j=1}^{n} v(a_i, s_j)")
        
        st.markdown("""
        Donde:
        - $E(a_i)$ es el valor esperado de la alternativa $a_i$
        - $n$ es el número de estados de la naturaleza
        - $v(a_i, s_j)$ es el valor (pago) de la alternativa $a_i$ en el estado $s_j$
        """)
        
        # Calcular el promedio para cada alternativa
        valores_esperados = np.mean(matriz_pagos, axis=1)
        
        # Mostrar resultados en una tabla
        resultados_laplace = pd.DataFrame({
            'Alternativa': indices,
            'Valor Esperado': valores_esperados
        })
        
        st.dataframe(resultados_laplace, width=800)
        
        # Encontrar la mejor alternativa
        if es_ganancia:
            mejor_idx = np.argmax(valores_esperados)
            mejor_valor = valores_esperados[mejor_idx]
            accion = "MAXIMIZAR ganancias"
            criterio = "mayor"
        else:
            mejor_idx = np.argmin(valores_esperados)
            mejor_valor = valores_esperados[mejor_idx]
            accion = "MINIMIZAR costos"
            criterio = "menor"
        
        st.success(f"**Resultado:** La mejor alternativa para {accion} es **{indices[mejor_idx]}** "
                  f"con un valor esperado de **{mejor_valor:.2f}** (la {criterio} media).")
    
    elif metodo == "Maximin/Minimax":
        st.markdown('<div class="subheader">Criterio Maximin / Minimax (Pesimista)</div>', unsafe_allow_html=True)
        
        st.markdown("""
        El criterio maximin (para pagos/ganancias) o minimax (para pérdidas/costos) es un 
        criterio pesimista. Selecciona la mejor de las peores situaciones posibles.
        
        Fórmulas matemáticas:
        """)
        
        if es_ganancia:
            st.latex(r"\max_{i} \left( \min_{j} v(a_i, s_j) \right) \quad \text{(Para ganancias)}")
            st.markdown("Buscamos **maximizar** el **mínimo** valor posible para cada alternativa.")
        else:
            st.latex(r"\min_{i} \left( \max_{j} v(a_i, s_j) \right) \quad \text{(Para costos)}")
            st.markdown("Buscamos **minimizar** el **máximo** costo posible para cada alternativa.")
        
        # Calcular el mínimo para cada alternativa (en caso de ganancias)
        # o calcular el máximo para cada alternativa (en caso de costos)
        if es_ganancia:
            extremos = np.min(matriz_pagos, axis=1)
            tipo_extremo = "Mínimos"
            accion_global = "MAXIMIZAR ganancias"
            criterio = "máximo de los mínimos (maximin)"
        else:
            extremos = np.max(matriz_pagos, axis=1)
            tipo_extremo = "Máximos"
            accion_global = "MINIMIZAR costos"
            criterio = "mínimo de los máximos (minimax)"
        
        # Mostrar resultados en una tabla
        resultados_maximin = pd.DataFrame({
            'Alternativa': indices,
            tipo_extremo: extremos
        })
        
        st.dataframe(resultados_maximin, width=800)
        
        # Encontrar la mejor alternativa
        if es_ganancia:
            mejor_alternativa_idx = np.argmax(extremos)
        else:
            mejor_alternativa_idx = np.argmin(extremos)
        
        mejor_valor = extremos[mejor_alternativa_idx]
        
        st.success(f"**Resultado:** La mejor alternativa para {accion_global} es **{indices[mejor_alternativa_idx]}** "
                  f"con {criterio} de **{mejor_valor:.2f}**.")
    
    elif metodo == "Savage (Arrepentimiento)":
        st.markdown('<div class="subheader">Criterio de Savage (Arrepentimiento)</div>', unsafe_allow_html=True)
        
        st.markdown("""
        El criterio de Savage utiliza una matriz de arrepentimientos (también llamada matriz de 
        pérdidas de oportunidad). El arrepentimiento se define como la diferencia entre el mejor 
        resultado posible en un estado dado y el resultado real obtenido.
        
        Fórmula matemática:
        """)
        
        st.latex(r"\min_{i} \left( \max_{j} R(a_i, s_j) \right)")
        
        st.markdown("""
        Donde:
        """)
        
        if es_ganancia:
            st.latex(r"R(a_i, s_j) = \max_{k} v(a_k, s_j) - v(a_i, s_j) \quad \text{(para matrices de ganancias)}")
        else:
            st.latex(r"R(a_i, s_j) = v(a_i, s_j) - \min_{k} v(a_k, s_j) \quad \text{(para matrices de costos)}")
        
        st.markdown("""
        El objetivo siempre es **minimizar** el arrepentimiento máximo, independientemente de 
        si trabajamos con ganancias o costos.
        """)
        
        # Calcular la matriz de arrepentimientos
        if es_ganancia:
            # Para ganancias: max - actual
            maximos_columnas = np.max(matriz_pagos, axis=0)
            matriz_arrepentimientos = maximos_columnas - matriz_pagos
            calculo_explicado = "Mejor resultado posible - Resultado actual"
        else:
            # Para costos: actual - min
            minimos_columnas = np.min(matriz_pagos, axis=0)
            matriz_arrepentimientos = matriz_pagos - minimos_columnas
            calculo_explicado = "Resultado actual - Mejor resultado posible"
        
        # Mostrar la matriz de arrepentimientos
        st.markdown(f"#### Matriz de Arrepentimientos")
        st.markdown(f"*Cálculo: {calculo_explicado}*")
        
        df_arrepentimientos = pd.DataFrame(matriz_arrepentimientos, columns=columnas, index=indices)
        st.dataframe(df_arrepentimientos, width=800)
        
        # Calcular el máximo arrepentimiento para cada alternativa
        maximos_arrepentimientos = np.max(matriz_arrepentimientos, axis=1)
        
        # Mostrar resultados en una tabla
        resultados_savage = pd.DataFrame({
            'Alternativa': indices,
            'Arrepentimiento Máximo': maximos_arrepentimientos
        })
        
        st.dataframe(resultados_savage, width=800)
        
        # Encontrar la mejor alternativa (mínimo de los máximos arrepentimientos)
        mejor_alternativa_idx = np.argmin(maximos_arrepentimientos)
        mejor_valor = maximos_arrepentimientos[mejor_alternativa_idx]
        
        st.success(f"**Resultado:** La mejor alternativa para MINIMIZAR el arrepentimiento máximo es **{indices[mejor_alternativa_idx]}** "
                  f"con un arrepentimiento máximo de **{mejor_valor:.2f}**.")
    
    elif metodo == "Hurwicz (Optimismo)":
        st.markdown('<div class="subheader">Criterio de Hurwicz (Índice de Optimismo)</div>', unsafe_allow_html=True)
        
        st.markdown("""
        El criterio de Hurwicz combina los criterios optimista y pesimista mediante un coeficiente 
        de optimismo α (alfa) donde 0 ≤ α ≤ 1:
        - Si α = 1, el decisor es completamente optimista
        - Si α = 0, el decisor es completamente pesimista
        
        Fórmula matemática:
        """)
        
        st.latex(r"H(a_i) = \alpha \cdot \max_{j} v(a_i, s_j) + (1-\alpha) \cdot \min_{j} v(a_i, s_j)")
        
        st.markdown("""
        Donde:
        - $H(a_i)$ es el valor de Hurwicz para la alternativa $a_i$
        - $\\alpha$ es el coeficiente de optimismo
        """)
        
        # Obtener coeficiente de optimismo
        alpha = st.slider("Coeficiente de optimismo (α):", min_value=0.0, max_value=1.0, value=0.5, step=0.01)
        
        # Calcular valores máximos y mínimos para cada alternativa
        maximos = np.max(matriz_pagos, axis=1)
        minimos = np.min(matriz_pagos, axis=1)
        
        # Calcular el valor de Hurwicz para cada alternativa
        valores_hurwicz = alpha * maximos + (1 - alpha) * minimos
        
        # Mostrar resultados en una tabla
        resultados_hurwicz = pd.DataFrame({
            'Alternativa': indices,
            'Máximo': maximos,
            'Mínimo': minimos,
            f'Valor Hurwicz (α={alpha})': valores_hurwicz
        })
        
        st.dataframe(resultados_hurwicz, width=800)
        
        # Encontrar la mejor alternativa
        if es_ganancia:
            mejor_alternativa_idx = np.argmax(valores_hurwicz)
            mejor_valor = valores_hurwicz[mejor_alternativa_idx]
            accion = "MAXIMIZAR ganancias"
            criterio = "mayor"
        else:
            mejor_alternativa_idx = np.argmin(valores_hurwicz)
            mejor_valor = valores_hurwicz[mejor_alternativa_idx]
            accion = "MINIMIZAR costos"
            criterio = "menor"
        
        st.success(f"**Resultado:** La mejor alternativa para {accion} es **{indices[mejor_alternativa_idx]}** "
                  f"con un valor de Hurwicz de **{mejor_valor:.2f}** (el {criterio} valor).")
        
        # Análisis adicional del coeficiente
        if alpha == 1.0:
            st.info("Con α=1.0, se aplica un criterio completamente optimista (Maximax).")
        elif alpha == 0.0:
            st.info("Con α=0.0, se aplica un criterio completamente pesimista (Maximin/Minimax).")
        else:
            tendencia = "optimista" if alpha > 0.5 else "pesimista" if alpha < 0.5 else "equilibrado"
            st.info(f"Con α={alpha}, se tiene una tendencia {tendencia} en la toma de decisiones.")