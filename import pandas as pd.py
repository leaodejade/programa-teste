import pandas as pd


dados = {  'anos': [2015,2018,2020],
            'populacao': [1000, 1200, 1300], 
            'inflacao' : [0.04,0.06,0.07],
            'PIB' : [50000, 55000, 60000],
            }
df = pd.DataFrame(dados)
df.head()
print(df.head())


df['resultado'] = df['PIB'] / df['populacao']
print('o pib per capita é:' ,df['resultado'])

inflacao_acumulada =  (1 + df['inflacao']).prod() - 1
print('a inflacao acumulada é:',inflacao_acumulada)



filtro = df['resultado'] > 47
anos_alto_ppc = df[filtro]
print(anos_alto_ppc)