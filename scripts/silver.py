import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def run_silver():
    print("Iniciando processamento da Camada Silver...")
    
    # 1. Leitura do arquivo da camada Bronze
    df = pd.read_csv('data/raw/dados_bronze.csv')

    # 2. Caracterização (Copie o resultado do terminal para o README depois)
    print("\n--- Relatório Básico para o README ---")
    print(f"Contagem inicial de linhas: {len(df)}")
    print(f"Contagem de nulos por coluna:\n{df.isnull().sum()}")

    # 3. Limpeza
    print("\nAplicando limpeza de dados...")
    # Padronização de nomes de colunas (snake_case)
    df.columns = [col.lower().replace(' ', '_').replace('-', '_') for col in df.columns]
    
    # Tratamento de duplicatas e nulos
    df = df.drop_duplicates()
    df = df.dropna() 
    
    print(f"Linhas restantes após limpeza: {len(df)}")

    # 4. Geração de 5 Gráficos
    print("Gerando gráficos na pasta /docs...")
    os.makedirs('docs', exist_ok=True)
    
    colunas_numericas = df.select_dtypes(include=['float64', 'int64']).columns
    colunas_texto = df.select_dtypes(include=['object']).columns
    graficos_gerados = 0
    
    # Tenta fazer gráficos de distribuição (histogramas) para colunas com números
    for i in range(min(3, len(colunas_numericas))):
        plt.figure(figsize=(8, 5))
        coluna = colunas_numericas[i]
        sns.histplot(df[coluna], bins=30, kde=True)
        plt.title(f'Distribuição de {coluna}')
        plt.tight_layout()
        plt.savefig(f'docs/grafico_{graficos_gerados+1}.png')
        plt.close()
        graficos_gerados += 1
        
    # Completa os 5 gráficos fazendo contagem das colunas de texto (ex: categorias)
    idx_texto = 0
    while graficos_gerados < 5 and idx_texto < len(colunas_texto):
        plt.figure(figsize=(10, 6))
        coluna = colunas_texto[idx_texto]
        top_valores = df[coluna].value_counts().head(10) # Pega os 10 maiores para não poluir
        sns.barplot(x=top_valores.values, y=top_valores.index)
        plt.title(f'Top 10 - {coluna}')
        plt.tight_layout()
        plt.savefig(f'docs/grafico_{graficos_gerados+1}.png')
        plt.close()
        graficos_gerados += 1
        idx_texto += 1

    # 5. Salvar em formato Parquet
    print("Salvando arquivo Parquet na Camada Silver...")
    os.makedirs('data/silver', exist_ok=True)
    df.to_parquet('data/silver/dados_silver.parquet', index=False)
    print("Sucesso! Camada Silver concluída e gráficos gerados.")

if __name__ == "__main__":
    run_silver()