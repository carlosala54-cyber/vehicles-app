import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# Leer los datos del archivo CSV
car_data = pd.read_csv('vehicles_us.csv')

st.header('Análisis de Anuncios de Venta de Coches')

# Botón para construir histograma
hist_button = st.button('Construir histograma')

if hist_button:
    st.write('Creando histograma para la columna odómetro')
    fig = go.Figure(data=[go.Histogram(x=car_data['odometer'])])
    fig.update_layout(title='Distribución del Odómetro')
    st.plotly_chart(fig, use_container_width=True)

# Botón para construir scatter plot
scatter_button = st.button('Construir gráfico de dispersión')

if scatter_button:
    st.write('Creando gráfico de dispersión: Odómetro vs Precio')
    fig2 = go.Figure(data=[go.Scatter(
        x=car_data['odometer'],
        y=car_data['price'],
        mode='markers'
    )])
    fig2.update_layout(title='Relación entre Odómetro y Precio')
    st.plotly_chart(fig2, use_container_width=True)