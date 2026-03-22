# Laboratório 01-A: Ingestão de Dados End-to-End

**Objetivo:** Implementar um pipeline de dados local utilizando a Arquitetura Medallion (Bronze, Silver e Gold).

## 1. Arquitetura do Projeto
O fluxo de dados foi construído da seguinte forma:
* **Fonte:** Kaggle (Global E-Commerce Dataset).
* **Processamento:** Python (Pandas).
* **Armazenamento Intermediário:** Formato Parquet.
* **Data Warehouse (Local):** PostgreSQL.

## 2. Instruções de Execução
Para reproduzir este projeto, siga os passos:
1. Instale as dependências: `pip install pandas sqlalchemy psycopg2-binary pyarrow matplotlib seaborn`
2. Coloque o arquivo CSV original em `data/raw/` com o nome `dataset_original.csv`.
3. Execute `python scripts/bronze.py` para a ingestão as-is.
4. Execute `python scripts/silver.py` para limpeza e geração de gráficos.
5. Execute `python scripts/gold.py` para carga no PostgreSQL.

## 3. Qualidade de Dados (Camada Silver)
Durante o processamento, a base original contava com 1.000.123 linhas. 
Após a padronização das colunas para `snake_case` e a remoção de duplicatas e nulos, a base final resultou em 40.100 linhas sólidas para análise de negócio. Os gráficos de distribuição estão disponíveis na pasta `/docs`.

## 4. Dicionário de Dados (Camada Gold)
O modelo foi estruturado em um *Star Schema*:
**Tabela `dim_tempo`:**
* `order_date`: Data da compra (Chave)
* `order_year`: Ano da compra
* `order_month`: Mês da compra
* `order_day`: Dia da compra

**Tabela `fato_ordens`:**
* `order_id`: Identificador único do pedido
* `order_date`: Data (Foreign Key)
* `abandoned_cart_before`: Indicador se o carrinho foi abandonado
* `fraud_risk_score`: Score de risco de fraude
* `profit_margin_percent`: Margem de lucro
* `order_priority`: Prioridade logística

## 5. Métricas de Negócio
Foram criadas queries SQL para responder a 5 perguntas estratégicas (Total de vendas, Margem média por prioridade, Risco médio de fraude, Abandono de carrinho e Volume de pedidos por ano usando JOIN). Os scripts e prints estão anexados à entrega.