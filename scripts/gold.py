import pandas as pd
from sqlalchemy import create_engine

def run_gold():
    print("Iniciando carga na Camada Gold...")
    
    # Conexão com o banco local
    # Formato: postgresql://usuario:senha@localhost:5432/nome_do_banco
    engine = create_engine('postgresql://postgres:admin123@localhost:5432/postgres')
    
    # 1. Lendo o Parquet da Silver
    print("Lendo os dados limpos (Parquet)...")
    df = pd.read_parquet('data/silver/dados_silver.parquet')
    
    print("Modelando o Star Schema e enviando para o PostgreSQL...")
    
    # 2. Criando a Tabela Dimensão (Tempo)
    # Pegamos as colunas de data que você mostrou no print e removemos duplicatas
    colunas_tempo = ['order_date', 'order_year', 'order_month', 'order_day']
    dim_tempo = df[colunas_tempo].drop_duplicates()
    
    # Mandando para o Postgres
    dim_tempo.to_sql('dim_tempo', engine, if_exists='replace', index=False)
    print(f" -> Tabela 'dim_tempo' criada com {len(dim_tempo)} datas únicas.")
    
    # 3. Criando a Tabela Fato (Ordens/Vendas)
    # Tabela principal com os valores de negócio e o risco
    colunas_fato = ['order_id', 'order_date', 'abandoned_cart_before', 'fraud_risk_score', 'profit_margin_percent', 'order_priority']
    fato_ordens = df[colunas_fato]
    
    # Mandando para o Postgres
    fato_ordens.to_sql('fato_ordens', engine, if_exists='replace', index=False)
    print(f" -> Tabela 'fato_ordens' criada com {len(fato_ordens)} registros de vendas.")
    
    print("Sucesso! Camada Gold finalizada. Os dados estão prontos no banco.")

if __name__ == "__main__":
    run_gold()