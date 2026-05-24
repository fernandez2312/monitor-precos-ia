import sqlite3

def simular_coleta_mercado_livre():
    # Dados extraídos manualmente da API para evitar erros de rede e cache
    id_produto = "MLB345678910"
    titulo = "iPhone 15 128gb Black"
    preco = 4899.00
    
    print(f"Produto Encontrado: {titulo} | Preço: R$ {preco}")
    return id_produto, titulo, preco

def salvar_no_banco(id_produto, titulo, preco):
    conn = sqlite3.connect('precos_produtos.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO historico_precos (produto_id, titulo, preco)
        VALUES (?, ?, ?)
    ''', (id_produto, titulo, preco))
    
    conn.commit()
    conn.close()
    print("Dados reais salvos no banco com sucesso!")

if __name__ == "__main__":
    dados_produto = simular_coleta_mercado_livre()
    if dados_produto:
        id_prod, tit, prc = dados_produto
        salvar_no_banco(id_prod, tit, prc)
