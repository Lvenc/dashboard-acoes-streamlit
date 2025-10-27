import pandas as pd
import yfinance as yf
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import date

# --- Configuração da Página ---
st.set_page_config(
    page_title="Dashboard de Análise de Ações",
    page_icon="📈",
    layout="wide"
)

# --- Título Principal ---
st.title("📈 Dashboard de Análise de Ações")

# --- Barra Lateral (Sidebar) ---
st.sidebar.header("Selecione os Filtros")

# Widget 1: Campo de texto para o Ticker
ticker = st.sidebar.text_input(
    "Digite o Ticker da Ação (ex: PETR4.SA, MGLU3.SA)",
    "PETR4.SA"  # Valor padrão
)

# Widget 2: Seletor de Data Inicial
data_inicial = st.sidebar.date_input(
    "Data Inicial",
    date(2023, 1, 1) # Valor padrão
)

# Widget 3: Seletor de Data Final
data_final = st.sidebar.date_input(
    "Data Final",
    date.today() # Valor padrão (hoje)
)

# --- Lógica Principal: Buscar e Processar os Dados ---
plot_container = st.container()

try:
    # Passo 1: Buscar os dados
    df = yf.download(ticker, start=data_inicial, end=data_final)

    # Checagem de segurança: Ver se o dataframe está vazio
    if df.empty:
        with plot_container:
            st.error(f"Não foram encontrados dados para '{ticker}' no período selecionado.")
    else:
        # Passo 2: Calcular as Médias Móveis
        df['MM_21'] = df['Close'].rolling(window=21).mean()
        df['MM_90'] = df['Close'].rolling(window=90).mean()

        # --- Exibir os Gráficos dentro do container ---
        with plot_container:
            st.subheader(f"Análise Técnica: {ticker}")

            # Gráfico 1: Preço e Médias Móveis
            fig_preco, ax_preco = plt.subplots(figsize=(15, 8))
            ax_preco.plot(df.index, df['Close'], label='Preço de Fechamento')
            ax_preco.plot(df.index, df['MM_21'], label='Média Móvel 21 dias', color='orange')
            ax_preco.plot(df.index, df['MM_90'], label='Média Móvel 90 dias', color='red')
            ax_preco.set_title(f'Preço de Fechamento e Médias Móveis - {ticker}')
            ax_preco.set_xlabel('Data')
            ax_preco.set_ylabel('Preço (R$)')
            ax_preco.legend()
            st.pyplot(fig_preco) # Comando do Streamlit para mostrar o gráfico

            st.divider() # Adiciona uma linha divisória

            # --- MUDANÇA DA CORREÇÃO ---
            # Gráfico 2: Volume de Negociação
            st.subheader(f"Volume de Negociação: {ticker}")
            fig_volume, ax_volume = plt.subplots(figsize=(15, 7))
            
            # Trocamos ax.bar() por df['Volume'].plot() (gráfico de linha)
            # que funciona perfeitamente com datas, como vimos no notebook.
            df['Volume'].plot(ax=ax_volume, color='gray')
            
            ax_volume.set_title(f'Volume Negociado - {ticker}')
            ax_volume.set_xlabel('Data')
            ax_volume.set_ylabel('Volume')
            st.pyplot(fig_volume) # Mostra o segundo gráfico
            # --- FIM DA MUDANÇA ---

except Exception as e:
    # Se o ticker estiver errado ou der outro problema:
    with plot_container:
        # Mensagem de erro melhorada
        st.error(f"Ocorreu um erro ao processar os dados para '{ticker}'.")
        st.write(f"Erro técnico: {e}") # Mostra o erro real