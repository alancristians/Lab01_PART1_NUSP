import pandas as pd

def run_bronze():
    print("Iniciando ingestão da Camada Bronze...")
    
    # Caminho onde está o arquivo que você acabou de baixar
    caminho_origem = 'data/raw/dataset_original.csv'
    
    # Fazendo a leitura do arquivo original
    df = pd.read_csv(caminho_origem)
    
    # Caminho onde vamos salvar a cópia bruta
    caminho_destino = 'data/raw/dados_bronze.csv'
    
    # Salvando a cópia "as-is" sem alterações
    df.to_csv(caminho_destino, index=False)
    
    print(f"Sucesso! {len(df)} linhas lidas e salvas na Camada Bronze.")

if __name__ == "__main__":
    run_bronze()