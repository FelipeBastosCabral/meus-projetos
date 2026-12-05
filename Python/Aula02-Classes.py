''' Se eu fosse não usar classe teria que fazer assim, mas com classe eu posso criar vários vendedores e cada um tem suas próprias vendas e metas, sem precisar criar variáveis separadas para cada vendedor.

vendedor = "Lira"

vendas = 400

meta = 500

if vendas >= meta:
    print("Bateu a meta")
else:
    print("Não bateu a meta")
'''

#Definindo uma classe, o def init inicia a classe, e dentro vem os parametros daquela classe, no caso o nome do vendedor. O self é uma referência a própria classe, e é usado para acessar variáveis que pertencem à classe. É como se fosse uma função que inicializa a classe, e o self é usado para acessar os atributos e métodos da classe. O self é uma convenção, mas você pode usar qualquer nome, mas é altamente recomendado usar self.
class Vendedor():
    def __init__(self, nome):
        self.nome = nome
        self.vendas = 0

    def vendeu(self,vendas):
        self.vendas = vendas

    def bateu_meta(self, meta):
        if self.vendas > meta:
            print(self.nome, "bateu a meta")
        else:
            print(self.nome, "não bateu a meta")

vendedor1 = Vendedor("Lira")
vendedor1.vendeu(1000)
vendedor1.bateu_meta(600)

vendedor2 = Vendedor("Alon")
vendedor2.vendeu(300)
vendedor2.bateu_meta(600)

'''
Eu poderia criar um arquivo separado para as classes, e importar elas no arquivo principal, assim eu poderia ter várias classes em arquivos separados, e importar elas quando eu precisar. Isso é uma boa prática de programação, pois deixa o código mais organizado e fácil de manter.

Isso que chamamos de POO, programação orientada a objetos, ou seja não está tudo em um arquivo definindo tudo

from classes import Vendedor
'''