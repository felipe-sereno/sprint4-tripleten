import plotly.express as px
import streamlit as st
import pandas as pd

data = pd.read_csv('vehicles.csv')

st.header('Vehicle Data Analysis')

hist_checkbox = st.checkbox('Generate histogram')  # cria um checkbox

if hist_checkbox:

    st.write(
        'Generating a histogram for the used car sales dataset:')

    # criar um histograma com Plotly
    fig1 = px.histogram(data, x='type', title='Distribution of Vehicle Types',
                        category_orders={
                            'type': data['type'].value_counts().index.tolist()},
                        text_auto=True, color_discrete_sequence=px.colors.qualitative.Set2)
    fig1.update_layout(showlegend=False, title_x=0.5,
                       yaxis_title='Count', xaxis_title='Vehicle Type')

    st.plotly_chart(fig1, use_container_width=True)

dispersion_checkbox = st.checkbox('Create dispersion plot')  # cria um checkbox

if dispersion_checkbox:

    st.write(
        'Generating a scatter plot for the used car sales dataset:')

    # criar um gráfico de dispersão com Plotly
    fig2 = px.scatter(data, x='odometer', y='price', title='Price vs Odometer',
                      color_discrete_sequence=px.colors.qualitative.Prism, hover_data=['model', 'condition', 'type'])
    fig2.update_layout(showlegend=False, title_x=0.5,
                       yaxis_title='Price', xaxis_title='Odometer')

    st.plotly_chart(fig2, use_container_width=True)

median_checkbox = st.checkbox(
    'Generate median price per type plot')  # cria um checkbox

if median_checkbox:

    st.write(
        'Generating a bar plot for the median price per vehicle type:')

    # criar um gráfico de barras com Plotly
    fig3 = px.bar(data.groupby('type')['price'].median().sort_values(ascending=False), title='Median Price by Vehicle Type',
                  text_auto=True, labels={'type': 'Vehicle Type', 'value': 'Median Price'},
                  color_discrete_sequence=px.colors.qualitative.Bold)
    fig3.update_layout(showlegend=False, title_x=0.5)
    st.plotly_chart(fig3, use_container_width=True)
