#o "a" ta adicionando informações no final do arquivo, mas não pode ler o arquivo, se quiser ler e escrever tem que usar o "r+"
#toda vez que rodar anexa, o \n adiciona uma linha em branco no final do arquivo, se não colocar o \n vai ficar tudo na mesma linha
#o "w" é que vai apagar tudo que tem no arquivo e escrever o que você colocar. Uma ideia talvez é usar o W para criar um novo arquivo colocando um nome diferente, mas se colocar o mesmo nome vai apagar tudo que tem no arquivo e escrever o que você colocar.


employee_file = open("Python/Aula04-Curso_beginners/parte17_readingfiles/employees.txt", "a")

employee_file.write ("Kelly - Customer Service\n")

employee_file.close()