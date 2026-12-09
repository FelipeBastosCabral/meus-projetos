## 10 COMANDOS EM SQL QUE VOCÊ PRECISA SABER ##

-- 1. Criação de Banco de Dados: CREATE DATABASE
CREATE DATABASE hashtag;

-- 2. Seleção do Banco de Dados: USE DATABASE
USE hashtag;

-- 3. Criação de tabelas no Banco de Bados selecionado: CREATE TABLE
CREATE TABLE Vendas(
	ID_Venda INT,
    Curso VARCHAR(100),
    Aluno VARCHAR(100),
    Estado VARCHAR(100),
    Valor DECIMAL(10, 2)
);

-- 4. Incluir dados na tabela: INSERT INTO
INSERT INTO Vendas(ID_Venda, Curso, Aluno, Estado, Valor)
VALUES
	(1, 'Excel', 'João', 'SP', 100),
    (2, 'VBA', 'Lucas', 'RJ', 50),
    (3, 'Excel', 'Alice', 'SP', 100),
    (4, 'Excel', 'Pedro', 'PE', 100),
    (5, 'VBA', 'Amanda', 'BA', 50),
    (6, 'Power BI', 'Rita', 'RS', 80),
    (7, 'Excel', 'Julia', 'RJ', 100),
    (8, 'Power BI', 'Caio', 'SP', 80),
    (9, 'Power BI', 'Lara', 'MG', 80),
    (10, 'Excel', 'Rogério', 'AC', 100);
    

-- 5. Selecionar dados de uma tabela: SELECT
SELECT * FROM Vendas;
SELECT Aluno, Curso, Valor FROM Vendas;


-- 6. Ordenar dados em uma tabela: ORDER BY
SELECT * FROM Vendas
ORDER BY Aluno;

-- 7. Filtrar dados em uma tabela: WHERE
SELECT * FROM Vendas
WHERE Estado = 'RJ';

-- 8. Alteração de valores dentro da tabela: UPDATE
UPDATE Vendas
SET Valor = 150
WHERE Curso = 'VBA';

-- 9. Exclusão de linhas da tabela: DELETE
DELETE FROM Vendas
WHERE ID_Venda = 10;


-- 10. Exclusão de todos os dados de uma tabela: TRUNCATE
TRUNCATE TABLE Vendas;


--join - informação de mais de uma tabela
--inner join - pelo menos uma corrêspondencia em ambas as tabelas (conjunto interseção)
--outer join - mesmo sem ter correspondencia em mais de uma tabela ele retorna

select colunas
from tabela1
inner join tabela 2
on tabela1.coluna=tabela2.coluna
--chave primeira ou estrangeira é o que conecta

-exemplo:
select * from tbl_Livro
inner join tbl_Autor

--Aliases
select L.Nome,Livro, E.Nome_editora
from tbl_Livro as L
inner join tbl_Editora as E

--OUTER JOINS (LEFT, RIGHT, FULL)
--tem como fazer pra trazer o que aparece ou nao, mas também excluindo tudo aquilo que não aparece
--o lef traz a correspondencia da tabela da esquerda (em relação a tabela da direita), e o right traz a correspondencia da tabela da direita (em relação a tabela da esquerda)

select coluna
from tabela_esq
left (outer) join tabela_dir
on tabela_esq.coluna=tabela_dir.coluna

--is null - para trazer valores nulos, ou seja, nao funciona = null, tem que ser is null

select colunas
fromo tabela_esq
right (outer) join tabela_dir
on tabela_esq.coluna=tabela_dir.coluna

--full join - traz tudo, mesmo que não tenha correspondencia em nenhuma das tabelas (combinando left e right join)

select colunas
from tabela1
full (outer) join tabela2
on tabela1.coluna=tabela2.coluna

--group by - agrupoa linhas baseado em semelhanças entre elas

select *
from employee

select gender
from employee
where gender is not null
group by gender
--agrupando por gênero, ou seja, vai trazer apenas os gêneros que existem na tabela, sem repetições. Todos do sexo feminino vão ser agrupados, e todos do sexo masculino também. Se houver algum gênero nulo, ele não vai aparecer.