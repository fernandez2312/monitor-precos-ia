import sqlite3
import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

def treinar_modelo():
    # 1. Conecta ao banco e carrega os dados usando o Pandas
    conn = sqlite3.connect('precos_produtos.db')
    df = pd.read_sql_query("SELECT preco, data_coleta FROM historico_precos ORDER BY data_coleta", conn)
    conn.close()
    
    print(f"Total de registros carregados para treino: {len(df)}")
    
    # 2. Engenharia de Recursos (Feature Engineering)
    # Criamos uma variável que representa o preço do dia anterior (Lag 1)
    df['preco_ontem'] = df['preco'].shift(1)
    
    # Removemos a primeira linha porque ela fica vazia (não tem "dia anterior" para o primeiro dia)
    df = df.dropna()
    
    # 3. Separar variáveis de entrada (X) e saída (y)
    X = df[['preco_ontem']] # O que a IA usa para prever (preço de ontem)
    y = df['preco']         # O que a IA tenta adivinhar (preço de hoje)
    
    # 4. Treinar o modelo de Regressão Linear
    modelo = LinearRegression()
    modelo.fit(X, y)
    print("Inteligência Artificial treinada com sucesso!")
    
    # 5. Salvar o modelo treinado em um arquivo físico (.pkl)
    with open('modelo_previsao.pkl', 'wb') as arquivo:
        pickle.dump(modelo, arquivo)
    print("Arquivo 'modelo_previsao.pkl' gerado com sucesso!")

if __name__ == "__main__":
    treinar_modelo()
