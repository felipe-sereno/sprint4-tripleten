import plotly.express as px
import streamlit as st
import pandas as pd

data = pd.read_csv('vehicles.csv')

st.header('Vehicle Data Analysis')

hist_button = st.button('Create histogram')  # criar um botão

if hist_button:

    st.write(
        'Criando um histograma para o conjunto de dados de anúncios de vendas de carros')

    # criar um histograma com Plotly
    fig_hist = px.histogram(data, x="type",
                            title="Distribution by vehicle type")

    st.plotly_chart(fig_hist, use_container_width=True)

dispersion_button = st.button('Create dispersion plot')  # criar um botão

if dispersion_button:

    st.write(
        'Criando um gráfico de dispersão para o conjunto de dados de anúncios de vendas de carros')

    # criar um gráfico de dispersão com Plotly
    fig_disp = px.scatter(data, x="days_listed", y="price",
                          title="Price vs Days Listed")

    st.plotly_chart(fig_disp, use_container_width=True)
