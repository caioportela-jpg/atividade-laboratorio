def extrair_nomes(lista_de_objetos):
  nomes = []
  for objeto in lista_de_objetos:
    nomes.append(objeto['nome'])
  return nomes

objetos = [
    {'nome': 'Paulo'},
    {'nome': 'Maria'},
    {'nome': 'Pedro'}
]

nomes_extraidos = extrair_nomes(objetos)
print(nomes_extraidos)