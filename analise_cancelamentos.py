# Python Insights - Analisando Dados com Python
# Case - Cancelamento de Clientes

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

print("=== PYTHON INSIGHTS - ANÁLISE DE CANCELAMENTOS ===")
print("Carregando dados...")

# Passo 1: Importar a base de dados
tabela = pd.read_csv("cancelamentos.csv")
print("✅ Dados carregados com sucesso!")
print()

# Passo 2: Visualizar a base de dados
print("=== INFORMAÇÕES GERAIS ===")
print(f"Quantidade de linhas: {tabela.shape[0]}")
print(f"Quantidade de colunas: {tabela.shape[1]}")
print()

print("=== PRIMEIRAS 5 LINHAS ===")
print(tabela.head())
print()

print("=== INFORMAÇÕES DAS COLUNAS ===")
print(tabela.info())
print()

print("=== ESTATÍSTICAS DESCRITIVAS ===")
print(tabela.describe())
print()

# Passo 3: Resolver problemas da base de dados
print("=== VERIFICANDO VALORES NULOS ===")
print(tabela.isnull().sum())
print()

print("=== VERIFICANDO DUPLICATAS ===")
print(f"Quantidade de linhas duplicadas: {tabela.duplicated().sum()}")
print()

print("=== TIPOS DE DADOS ===")
print(tabela.dtypes)
print()

# Passo 4: Análise Inicial
print("=== COLUNAS DISPONÍVEIS ===")
print(tabela.columns.tolist())
print()

# Procurar por colunas relacionadas a cancelamento
colunas_cancelamento = [col for col in tabela.columns if 'cancel' in col.lower() or 'churn' in col.lower()]
print(f"Colunas relacionadas a cancelamento: {colunas_cancelamento}")
print()

# Se encontrarmos uma coluna de cancelamento, vamos analisar
if colunas_cancelamento:
    coluna_cancelamento = colunas_cancelamento[0]
    print(f"=== ANÁLISE DE CANCELAMENTOS - Coluna: {coluna_cancelamento} ===")
    
    # Contagem de cancelamentos
    cancelamentos = tabela[coluna_cancelamento].value_counts()
    print("Distribuição de cancelamentos:")
    print(cancelamentos)
    print()
    
    # Percentual de cancelamentos
    total_clientes = len(tabela)
    if len(cancelamentos) == 2:  # Se há apenas 2 valores (ex: 0 e 1, ou True/False)
        clientes_cancelados = cancelamentos.iloc[0] if cancelamentos.index[0] in [1, True, 'Sim', 'Yes'] else cancelamentos.iloc[1]
        percentual_cancelamento = (clientes_cancelados / total_clientes) * 100
        print(f"Total de clientes: {total_clientes}")
        print(f"Clientes que cancelaram: {clientes_cancelados}")
        print(f"Percentual de cancelamento: {percentual_cancelamento:.2f}%")
    else:
        print("Estrutura de dados de cancelamento não reconhecida")
else:
    print("Nenhuma coluna de cancelamento encontrada. Vamos verificar todas as colunas:")
    for col in tabela.columns:
        print(f"Coluna '{col}': {tabela[col].dtype} - Valores únicos: {tabela[col].nunique()}")

# Passo 5: Análise detalhada
if colunas_cancelamento:
    coluna_cancelamento = colunas_cancelamento[0]
    
    print("\n=== ANÁLISE DETALHADA DOS CANCELAMENTOS ===")
    
    # Análise por diferentes características dos clientes
    print("\n1. ANÁLISE POR CARACTERÍSTICAS DOS CLIENTES:")
    
    # Vamos analisar cada coluna categórica
    colunas_categoricas = tabela.select_dtypes(include=['object']).columns
    for coluna in colunas_categoricas:
        if coluna != coluna_cancelamento:  # Não analisar a própria coluna de cancelamento
            print(f"\n--- Análise por {coluna} ---")
            analise = tabela.groupby([coluna, coluna_cancelamento]).size().unstack(fill_value=0)
            if len(analise.columns) == 2:  # Se há apenas 2 valores de cancelamento
                analise['%_cancelamento'] = (analise.iloc[:, 1] / (analise.iloc[:, 0] + analise.iloc[:, 1]) * 100).round(2)
                print(analise)
    
    # Análise por características numéricas
    print("\n2. ANÁLISE POR CARACTERÍSTICAS NUMÉRICAS:")
    colunas_numericas = tabela.select_dtypes(include=['int64', 'float64']).columns
    for coluna in colunas_numericas:
        if coluna != 'id':  # Pular coluna ID
            print(f"\n--- Estatísticas de {coluna} por cancelamento ---")
            stats = tabela.groupby(coluna_cancelamento)[coluna].agg(['mean', 'median', 'std', 'min', 'max'])
            print(stats)
    
    # Criar gráfico de barras para visualizar cancelamentos
    print("\n3. CRIANDO VISUALIZAÇÕES...")
    
    # Gráfico de barras simples para cancelamentos
    fig = px.bar(
        x=cancelamentos.index, 
        y=cancelamentos.values,
        title="Distribuição de Cancelamentos",
        labels={'x': 'Status', 'y': 'Quantidade'}
    )
    fig.show()
    
    print("✅ Análise concluída! Verifique os gráficos que foram gerados.")
else:
    print("Primeiro execute a análise anterior para identificar a coluna de cancelamento.")

print("\n=== ANÁLISE CONCLUÍDA ===")
print("Verifique os resultados acima para identificar padrões nos cancelamentos.")

