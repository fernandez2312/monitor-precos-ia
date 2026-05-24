import streamlit as str
import pandas as pd
import sqlite3
import requests
import plotly.express as px

str.set_page_config(page_title="Monitor de Preços IA", layout="wide")

str.title("📱 Sistema de Monitoramento & Previsão de Preços com IA")
str.subheader("Análise preditiva para o iPhone 15 128gb")

# 1. Carregar dados do banco para o gráfico
conn = sqlite3.connect('precos_produtos.db')
df = pd.read_sql_query("SELECT data_coleta, preco FROM historico_precos ORDER BY data_coleta", conn)
conn.close()

# Layout em duas colunas
col1, col2 = str.columns([2, 1])

with col1:
    str.markdown("### 📈 Histórico de Preços Real")
    # Cria um gráfico interativo com o Plotly
    fig = px.line(df, x='data_coleta', y='preco', labels={'data_coleta': 'Data', 'preco': 'Preço (R$)'})
    fig.update_traces(line_color='#29B6F6', line_width=3)
    str.plotly_chart(fig, use_container_width=True)

with col2:
    str.markdown("### 🤖 Previsão da Inteligência Artificial")
    str.write("Clique no botão abaixo para consultar nossa API de Machine Learning e calcular a tendência do mercado para amanhã.")
    
    if str.button("Prever Preço de Amanhã", type="primary"):
        try:
            # Consome a API que você criou na fase anterior
            resposta = requests.get("http://127.0.0")
            dados = resposta.json()
            
            if "erro" not in dados:
                preco_hoje = dados["preco_atual_hoje"]
                preco_amanha = dados["previsao_preco_amanha"]
                
                # Calcula a variação percentual
                variacao = ((preco_amanha - preco_hoje) / preco_hoje) * 100
                
                # Exibe em formato de Card de Métrica
                str.metric(
                    label="Preço Estimado para Amanhã", 
                    value=f"R$ {preco_amanha}", 
                    delta=f"{variacao:.2f}% na tendência"
                )
            else:
                str.error("Erro na API: " + dados["erro"])
        except Exception as e:
            str.error("Certifique-se de que a API está rodando no terminal! Erro: " + str(e))
