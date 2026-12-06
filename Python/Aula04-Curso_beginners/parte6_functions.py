#functions
#coleçao de codigo que executa uma tarefa específica
#chama a função e organiza o código
#def é a palavra que define que vai vir uma fun;cao pro python
#depois voce precisa chamar a função: nome dela e os parenteses
#significa que sempre que chama essa função precisa dar um nome pra ela
#com o parametro ali name dentro do parenteses

def say_hi(name, age):
    print("Hello " + name + " You are " + age)


say_hi("Mike", "35")
say_hi("Steve", "70")


#return statement
#depois do return nao da pra colocar mais nenhum codigo
#o return quebra da função

def cube(num):
    return num*num*num

result = cube(4)
print(result)

