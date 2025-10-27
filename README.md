# 📈 Dashboard Interativo de Análise de Ações

Este é um projeto de análise de dados que cria um dashboard web interativo para visualizar e analisar dados históricos de ações da bolsa de valores.

O dashboard é construído inteiramente em Python, utilizando as bibliotecas Streamlit, Pandas e yfinance.

## 🚀 Funcionalidades Principais

* **Dados em Tempo Real:** Busca dados históricos de qualquer ação listada no Yahoo Finance (`yfinance`).
* **Interface Interativa:** O usuário pode selecionar dinamicamente o ticker da ação (ex: `PETR4.SA`, `MGLU3.SA`, `AAPL`) e o período de análise (datas inicial e final).
* **Análise Técnica:** Calcula e plota automaticamente as Médias Móveis de 21 e 90 dias, sobrepostas ao preço de fechamento.
* **Visualização de Volume:** Exibe um gráfico separado para o volume de negociação diário.

## 🛠️ Tecnologias Utilizadas

* **Python:** Linguagem principal do projeto.
* **Streamlit:** Biblioteca utilizada para construir e hospedar o dashboard web interativo.
* **Pandas:** Usado para manipulação, processamento e cálculo das médias móveis.
* **yfinance:** Biblioteca para download dos dados financeiros do Yahoo Finance.
* **Matplotlib / Seaborn:** Utilizados para a criação dos gráficos.

## 🔗 Veja ao Vivo!

* [Clique aqui para ver o dashboard ao vivo!](https://painel-acoes-lvenc.streamlit.app/)
