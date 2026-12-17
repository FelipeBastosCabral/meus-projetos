#o "r" é que só quer ler, se for ""w" pode mudar o arquivo, "a" é anexar informações no final do arquivo e tem o "r+" que significa ler e escrever

#se tivesse na pasta principal era so colocar emplyee_file = open("employees.txt", "r") e pronto

employee_file = open("Python/Aula04-Curso_beginners/parte17_readingfiles/employees.txt", "r")

print(employee_file.read())

employee_file.close()
