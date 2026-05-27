import pandas as pd

df_roupas = pd.read_excel('../vendas_roupas.xlsx')

print(df_roupas.head())

print(f'\nTotal de unidades vendidas: ')
print(df_roupas['Unidades Vendidas'].sum())

print(f'\nMédia dos preços práticados (R$): ')
print(df_roupas['Preço por Unidade (R$)'].mean())

print(f'\nProduto de maior faturamento (R$): ')
print(df_roupas['Faturamento Total (R$)'].max())

print(f'\nProduto de menor faturamento (R$): ')
print(df_roupas['Faturamento Total (R$)'].min())

avaliacoes_baixas = df_roupas[df_roupas['Satisfação'] == 'BAIXO']
avaliacoes_altas = df_roupas[df_roupas['Satisfação'] == 'MUITO ALTO']

print(f'\nProdutos com avaliação baixa: ')
print(avaliacoes_baixas['Produto'])

baixas = df_roupas['Satisfação'] == 'BAIXA'
print(df_roupas[df_roupas['Satisfação'] == 'BAIXO'][['Produto','Satisfação']])