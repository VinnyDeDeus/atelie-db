PRAGMA foreign_keys = ON;

INSERT INTO ARTISTA VALUES
(1, 'Edward Munch', NULL),
(2, 'Leonardo da Vinci', NULL),
(3, 'Sandro Botticelli', NULL),
(4, 'Vincent van Gogh', NULL);

INSERT INTO CLIENTE VALUES
(1, 'Museu Nacional', '(47) 21982000'),
(2, 'Museu do Louvre', '(33) 140205317'),
(3, 'Galleria degli Uffizi', '(39) 055294883'),
(4, 'Museu Van Gogh', '(31) 205705200');

INSERT INTO VENDA VALUES
(1, '2024-12-25', 1),
(2, '2025-02-01', 2),
(3, '2026-02-15', 3);

INSERT INTO OBRA VALUES
(101, 'O Grito', 1893, 'Não disponível', 1, 1),
(102, 'Mona Lisa', 1503, 'Não disponível', 2, 2),
(103, 'O Nascimento de Vênus', 1485, 'Não disponível', 3, 3),
(104, 'Autorretrato com Chapéu de Feltro Cinza', 1887, 'Em restauração', 4, NULL);

INSERT INTO RESTAURACAO VALUES
(1004, '2026-02-20', 104);
