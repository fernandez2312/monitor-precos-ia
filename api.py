from fastapi import FastAPI
import pickle
import sqlite3

app = FastAPI(title="API de Previsão de Preços com IA")

# 1. Carrega o modelo de IA na memória assim que a API inicia
with open('modelo_previsao.pkl', 'rb') as arquivo:
    modelo = pickle.load(arquivo)

@app.get("/")
def home():
    return {"mensagem": "API de Previsão Online! Acesse /prever para ver a mágica."}

@app.get("/prever")
def prever_preco():
    # 2. Busca o último preço registrado no banco de dados
    conn = sqlite3.connect('precos_produtos.db')
    cursor = conn.cursor()
    cursor.execute("SELECT preco FROM historico_precos ORDER BY data_coleta DESC LIMIT 1")
    resultado = cursor.fetchone()
    conn.close()
    
    if not resultado:
        return {"erro": "Nenhum histórico de preço encontrado no banco."}
        
    preco_atual = resultado[0]
    
    # 3. Usa a IA para prever o preço do dia seguinte
    # Passamos o preço atual dentro de colchetes extras pq o Scikit-Learn espera uma matriz [[X]]
    previsao = modelo.predict([[preco_atual]])
    preco_previsto = round(float(previsao[0]), 2)
    
    # 4. Retorna a resposta estruturada em JSON
    return {
        "produto": "iPhone 15 128gb Black",
        "preco_atual_hoje": preco_atual,
        "previsao_preco_amanha": preco_previsto
    }
