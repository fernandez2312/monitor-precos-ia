import sqlite3

def inicializar_banco():
    # Conecta ao arquivo de banco de dados (será criado automaticamente)
    conn = sqlite3.connect('precos_produtos.db')
    cursor = conn.cursor()
    
    # Cria a tabela caso ela não exista
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS historico_precos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            produto_id TEXT,
            titulo TEXT,
            preco REAL,
            data_coleta DATE DEFAULT (DATE('now', 'localtime'))
        )
    ''')
    
    conn.commit()
    conn.close()
    print("Banco de dados e tabela inicializados com sucesso!")

if __name__ == "__main__":
    inicializar_banco()
