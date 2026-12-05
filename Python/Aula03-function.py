#Python é case sensitive, ou seja, diferencia maiúsculas de minúsculas. Por exemplo, a variável "nome" é diferente de "Nome".

produtos = ["ABC123", "abd012", " ABS111", "AbB222"]
texto = "abd012"

'''texto = texto.upper() #Transforma o texto em maiúsculo
texto = texto.strip() #Remove espaços em branco no início e no final do texto
print(texto)'''

def tratar_texto(texto): #função e dentro do parentese é um argumento, que é uma variável que vai receber um valor quando a função for chamada
    texto = texto.upper()
    texto = texto.strip()
    return texto #return é usado para retornar um valor da função, ou seja, quando a função for chamada, ela vai retornar o valor que está depois do return

texto = "abd012"
texto = tratar_texto(texto)
print(texto)

for i, produto in enumerate(produtos): #enumerate é uma função que retorna o índice e o valor do elemento da lista, ou seja, ele vai percorrer a lista e retornar o índice e o valor do elemento
    produtos[i] = tratar_texto(produto) #chamando a função tratar_texto e passando o produto como argumento, e atribuindo o valor retornado pela função para a posição i da lista produtos

print (produtos)