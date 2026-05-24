# 📱 Sistema de Monitoramento & Previsão de Preços com IA (End-to-End)

Este é um projeto completo de dados (End-to-End) focado na simulação do mercado de smartphones (iPhone 15). O ecossistema integra engenharia de dados, ciência de dados e engenharia de inteligência artificial.

## 🚀 Arquitetura do Projeto

O sistema foi estruturado em três camadas principais:

1. **Engenharia de Dados (`database.py` / `coletor.py` / `gerar_historico.py`)**
   * Configuração de banco de dados relacional local com **SQLite**.
   * Ingestão e manipulação de massa histórica simulada para modelagem matemática temporal.

2. **Ciência de Dados (`treinar_ia.py`)**
   * Análise de séries temporais com **Pandas**.
   * Engenharia de recursos (*Feature Engineering*) utilizando conceitos de defasagem temporal (*Lag*).
   * Treinamento de modelo preditivo utilizando **Scikit-Learn (LinearRegression)**.
   * Persistência de modelo em arquivo binário binário `.pkl`.

3. **Desenvolvedor IA (`api.py` / `app.py`)**
   * Desenvolvimento de API de alta performance com **FastAPI** para entrega das predições em JSON.
   * Criação de uma interface gráfica web e interativa com **Streamlit** e gráficos dinâmicos via **Plotly**.

---

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python
* **Armazenamento:** SQLite3
* **Manipulação & IA:** Pandas, Scikit-Learn
* **Aplicações Web:** FastAPI, Uvicorn, Streamlit, Requests, Plotly

---

## 🏃‍♂️ Como Executar o Projeto

### 1. Instalar as Dependências
Com o seu ambiente virtual ativado, execute:
```bash
pip install -r requirements.txt
```

### 2. Inicializar o Banco de Dados e Histórico
```bash
python database.py
python coletor.py
python gerar_historico.py
```

### 3. Treinar o Modelo de Machine Learning
```bash
python treinar_ia.py
```

### 4. Rodar a API de Previsão (Terminal 1)
```bash
uvicorn api:app --reload
```

### 5. Iniciar o Painel Visual (Terminal 2)
```bash
streamlit run app.py
```
