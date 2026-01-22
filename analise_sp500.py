import pandas as pd

# Dados históricos do S&P 500 (2015-2024)
# Fonte: Slickcharts (Total Returns)
dados = {
    'ano': [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024],
    'retorno': [0.0138, 0.1196, 0.2183, -0.0438, 0.3149, 0.1840, 0.2871, -0.1811, 0.2629, 0.2502]
}

df = pd.DataFrame(dados)

print("--- Análise do S&P 500 (2015-2024) ---\n")
print(df)
print("\n")

# Estatísticas Básicas
media_retorno = df['retorno'].mean()
volatilidade = df['retorno'].std()
print(f"Média de Retorno Anual: {media_retorno:.2%}")
print(f"Volatilidade (Desvio Padrão): {volatilidade:.2%}")
print("\n")

# Anos com retorno positivo
filtro_positivo = df['retorno'] > 0
anos_positivos = df[filtro_positivo]
print("Anos com Retorno Positivo:")
print(anos_positivos)
print("\n")

# Simulação de Investimento
investimento_inicial = 10000
df['valor_investimento'] = investimento_inicial * (1 + df['retorno']).cumprod()

# Ajustando para o valor inicial antes do primeiro ano, ou apenas mostrando o acumulado
# O cumprod acumula a partir do primeiro item.
# Se investimos no início de 2015, ao final de 2015 temos 10000 * (1 + 0.0138).
print(f"Evolução de um investimento inicial de R$ {investimento_inicial:,.2f}:")
print(df[['ano', 'retorno', 'valor_investimento']])

valor_final = df['valor_investimento'].iloc[-1]
retorno_total = (valor_final - investimento_inicial) / investimento_inicial

print(f"\nValor Final: R$ {valor_final:,.2f}")
print(f"Retorno Total Acumulado: {retorno_total:.2%}")
