# Teoría de las Decisiones - Aplicación Streamlit

Aplicación interactiva para resolver problemas de **Decisión bajo Incertidumbre** utilizando los principales criterios de decisión.

## 📋 Descripción

Esta aplicación permite resolver problemas de toma de decisiones bajo incertidumbre aplicando los cuatro criterios fundamentales:
- Criterio de Laplace
- Criterio Maximin/Minimax (Pesimista)
- Criterio de Savage (Arrepentimiento)
- Criterio de Hurwicz (Optimismo)

La aplicación está desarrollada con Python y Streamlit, proporcionando una interfaz intuitiva y amigable para el usuario.

## 🚀 Instalación

### Prerrequisitos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Instalación de dependencias

1. Clona este repositorio o descarga los archivos.

2. (Opcional) Crea un entorno virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate  # En Windows: venv\Scripts\activate
   ```

3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## ▶️ Ejecución

Para ejecutar la aplicación, usa el siguiente comando:

```bash
streamlit run app.py
```

La aplicación se abrirá automáticamente en tu navegador predeterminado. También puedes acceder a ella desde:
- Local URL: http://localhost:8501
- Network URL: http://[tu-ip-local]:8501

## 📖 Uso de la Aplicación

### 1. Configuración Inicial

Al iniciar la aplicación, verás la pantalla de introducción. Para comenzar:

1. En el panel izquierdo, selecciona el criterio de decisión que deseas aplicar.
2. En la sección principal, configura la matriz de pagos:
   - Ingresa el número de alternativas
   - Ingresa el número de estados de la naturaleza
   - Selecciona si trabajas con una matriz de Ganancias o Costos
3. Haz clic en "Crear Matriz"

### 2. Ingreso de Datos

Una vez creada la matriz:

1. Ingresa los valores correspondientes en cada celda.
2. Haz clic en el botón "💾 Guardar cambios en la matriz" para confirmar los valores.

### 3. Aplicación de Criterios

Selecciona el criterio deseado en el menú lateral para aplicarlo a la matriz:

- **Laplace**: Asigna igual probabilidad a todos los estados de la naturaleza
- **Maximin/Minimax**: Criterio pesimista que maximiza la ganancia mínima o minimiza el costo máximo
- **Savage (Arrepentimiento)**: Minimiza la máxima pérdida de oportunidad
- **Hurwicz (Optimismo)**: Combina optimismo y pesimismo con un coeficiente α

Cada criterio mostrará:
- Explicación teórica del método
- Fórmulas matemáticas correspondientes
- Resultados detallados del cálculo
- Interpretación del resultado óptimo

## 🧠 Conceptos Clave

### Tipos de Matrices

- **Matriz de Ganancias**: Valores más altos son preferibles (utilidades, ingresos, beneficios)
- **Matriz de Costos**: Valores más bajos son preferibles (costos, gastos, pérdidas)

### Criterios de Decisión

1. **Laplace**: Basado en el principio de razón insuficiente
2. **Maximin/Minimax**: Enfoque pesimista
3. **Savage**: Minimiza el arrepentimiento máximo
4. **Hurwicz**: Combina optimismo y pesimismo

## 🛠️ Tecnologías Utilizadas

- [Python](https://www.python.org/) - Lenguaje de programación principal
- [Streamlit](https://streamlit.io/) - Framework para aplicaciones web interactivas
- [NumPy](https://numpy.org/) - Biblioteca para cálculos numéricos
- [Pandas](https://pandas.pydata.org/) - Biblioteca para manipulación de datos

