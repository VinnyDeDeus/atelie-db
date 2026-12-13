PRAGMA foreign_keys = ON;

INSERT INTO Artista (id_artista, nome, contato) VALUES
(1, 'Edward Munch', 'Não informado'),
(2, 'Leonardo da Vinci', 'Não informado'),
(3, 'Sandro Botticelli', 'Não informado'),
(4, 'Vincent van Gogh', 'Não informado');

INSERT INTO Cliente (id_cliente, nome, contato) VALUES
(1, 'Museu Nacional', '(47) 21982000'),
(2, 'Museu do Louvre', '(33) 140205317'),
(3, 'Galleria degli Uffizi', '(39) 055294883'),
(4, 'Museu Van Gogh', '(31) 205705200');

INSERT INTO Venda (id_venda, data_venda, id_cliente) VALUES
(1, '2024-12-25', 1),
(2, '2025-02-01', 2),
(3, '2026-02-15', 3);

INSERT INTO Obra (id_obra, titulo, ano_criacao, status, id_artista, id_venda) VALUES
(101, 'O Grito', 1893, 'Não disponível', 1, 1),
(102, 'Mona Lisa', 1503, 'Em restauração', 2, 2),
(103, 'O Nascimento de Vênus', 1485, 'Não disponível', 3, 3),
(104, 'Autorretrato com Chapéu de Feltro Cinza', 1887, 'Disponível', 4, NULL);

INSERT INTO Restauracao (id_rest, data_rest, id_obra) VALUES
(1001, '2024-12-25', 101),
(1002, '2025-02-01', 102),
(1003, '2026-02-15', 103),
(1004, '2026-02-20', 104);