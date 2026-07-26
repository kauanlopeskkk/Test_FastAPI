-- Passo 1: Criar a tabela Livros
CREATE TABLE Livros (
    id INT IDENTITY(1,1) PRIMARY KEY,
    titulo NVARCHAR(255) NOT NULL,
    autor NVARCHAR(255) NOT NULL,
    ano INT NOT NULL,
    genero NVARCHAR(100) NOT NULL,
    disponivel BIT NOT NULL DEFAULT 1
);

-- Passo 2: Inserir 5 livros ficticios
INSERT INTO Livros (titulo, autor, ano, genero, disponivel) VALUES
('O Enigma de Andromeda', 'Carla Mendes', 1998, 'Ficcao Cientifica', 1),
('Sombras do Passado', 'Ricardo Alves', 1935, 'Drama', 0),
('A Ultima Fronteira', 'Marina Costa', 2015, 'Aventura', 1),
('Ventos do Sul', 'Joao Barbosa', 1972, 'Romance', 1),
('O Guardiao das Estrelas', 'Beatriz Nunes', 2020, 'Fantasia', 0);

-- Passo 3: Selecionar todos os livros disponiveis
SELECT * FROM Livros WHERE disponivel = 1;

-- Passo 4: Atualizar a disponibilidade de 1 livro
UPDATE Livros SET disponivel = 1 WHERE titulo = 'Sombras do Passado';

-- Passo 5: Listar os livros do mais recente para o mais antigo
SELECT * FROM Livros ORDER BY ano DESC;

-- Passo 6: Deletar um livro com ano anterior a 1940
DELETE FROM Livros WHERE ano < 1940;

-- Passo 7: Apagar e recriar a tabela Livros
DROP TABLE Livros;

CREATE TABLE Livros (
    id INT IDENTITY(1,1) PRIMARY KEY,
    titulo NVARCHAR(255) NOT NULL,
    autor NVARCHAR(255) NOT NULL,
    ano INT NOT NULL,
    genero NVARCHAR(100) NOT NULL,
    disponivel BIT NOT NULL DEFAULT 1
);
