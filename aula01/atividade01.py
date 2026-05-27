import pandas as pd

categoria = ['Literatura Brasileira', 'Literatura Estrangeira', 'Ciências', 'Matemática', 'História']
lista_estoque = [12, 9, 18, 14, 20]
lista_emprestados = [4, 2, 7, 5, 6]

estoque = pd.Series(lista_estoque, index = categoria)
emprestados = pd.Series(lista_emprestados, index = categoria)

estoque['Filosofia'] = None
print(estoque)


disponiveis = estoque - emprestados

print('\nDisponiveis')
print(disponiveis)

