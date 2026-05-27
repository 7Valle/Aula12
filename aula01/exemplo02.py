import pandas as pd
#pip install openpyxl

df_vendas = pd.read_excel('../vendas_eletronicos.xlsx')
#print(df_vendas)
print(df_vendas.head())

print(f'\n{df_vendas['Faturamento Total (R$)']}')


print(f'\nFaturamento total: R$ {df_vendas['Faturamento Total (R$)'].sum()}')


#print(f'\nMaior valor de faturamento: R$ {df_vendas['Faturamento Total (R$)'].max()}')
print('\nMaior valor de faturamento: ')
valor = df_vendas['Faturamento Total (R$)'].max()
print(df_vendas[df_vendas['Faturamento Total (R$)'] == valor][['Produto', 'Faturamento Total (R$)']])

print(f'\nMenor valor de faturamento: R$ {df_vendas['Faturamento Total (R$)'].min()}')


print(f'\nMédia dos preços praticados: R$ {df_vendas['Preço por Unidade (R$)'].mean()}')
print(f'\nProdutos com vendas abaixo da média: R$ {df_vendas['Preço por Unidade (R$)'].mean()}')

media_vendidos = df_vendas['Unidades Vendidas'].mean()
print(f'\nMédia Vendidos: {media_vendidos}')

print(f'\nProdutos Abaixo da média vendida:')
print(df_vendas[df_vendas['Unidades Vendidas'] < media_vendidos])
