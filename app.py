import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("Meu Primeiro Teste com Streamlit")

# Criando um botão
if st.button('Gerar Gráfico de Onda'):
    # Lógica do gráfico (Simulando uma onda senoidal)
    x = np.linspace(0, 10, 100)
    y = np.sin(x)

    fig, ax = plt.subplots()
    ax.plot(x, y, color='blue', label='Sinal de Teste')
    ax.set_title("Exemplo de Gráfico Interativo")
    ax.legend()

    # Comando mágico para mostrar o gráfico no site
    st.pyplot(fig)
else:
    st.write("Clique no botão acima para ver o resultado!")