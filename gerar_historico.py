import sqlite3
import random
from datetime import datetime, timedelta

def simular_historico():
    conn = sqlite3.connect('precos_produtos.db')
    cursor = conn.cursor()
    
    # Busca o produto base que você acabou de salvar com sucesso
    cursor.execute("SELECT produto_id, titulo, preco FROM historico_precos LIMIT 1")
    produto = cursor.fetchone()
    
    if not produto:
        print("Erro: Nenhum produto base encontrado no banco de dados!")
        conn.close()
        return
        
    prod_id, titulo, preco_base = produto
    print(f"Gerando historico retroativo de 30 dias para: {titulo}")
    
    # Limpa a tabela para reconstruir a linha do tempo perfeita
    cursor.execute("DELETE FROM historico_precos")
    hoje = datetime.now()
    preco_atual = preco_base
    
    # Gera registros voltando do dia 30 até o dia de hoje
    for i in range(30, -1, -1):
        data_registro = (hoje - timedelta(days=i)).strftime('%Y-%m-%d')
        # Cria pequenas flutuações diárias de mercado (entre -1.5% e +1.5%)
        variacao = random.uniform(-0.015, 0.015) 
        preco_atual = round(preco_atual * (1 + variacao), 2)
        
        cursor.execute('''
            INSERT INTO historico_precos (produto_id, titulo, preco, data_coleta)
            VALUES (?, ?, ?, ?)
        ''', (prod_id, titulo, preco_atual, data_registro))
        
    conn.commit()
    conn.close()
    print("Historico de 31 dias inserido no banco com sucesso!")

if __name__ == "__main__":
    simular_historico()
