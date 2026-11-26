-- gerar tabelas
CREATE TABLE ARTISTA (
  id_artista INTEGER NOT NULL,
  nome VARCHAR(100) NOT NULL,
  contato VARCHAR(50),
  PRIMARY KEY (id_artista)
);

CREATE TABLE OBRA (
  id_obra INTEGER NOT NULL,
  titulo VARCHAR(50) NOT NULL,
  ano_criacao INTEGER,
  status VARCHAR(25) NOT NULL DEFAULT 'Em fila',
  id_artista INTEGER,
  PRIMARY KEY (id_obra),
  FOREIGN KEY (id_artista) REFERENCES ARTISTA (id_artista)
);

CREATE TABLE CLIENTE (
  id_cliente INTEGER NOT NULL,
  nome VARCHAR(100) NOT NULL,
  contato VARCHAR(50) NOT NULL,
  PRIMARY KEY (id_cliente)
);

CREATE TABLE VENDA (
  id_venda INTEGER NOT NULL,
  data_venda DATE NOT NULL,
  id_cliente INTEGER NOT NULL,
  id_obra INTEGER NOT NULL,
  PRIMARY KEY (id_venda),
  FOREIGN KEY (id_cliente) REFERENCES CLIENTE (id_cliente),
  FOREIGN KEY (id_obra) REFERENCES OBRA (id_obra)
);

CREATE TABLE RESTAURACAO (
  id_restauracao INTEGER NOT NULL,
  data_rest DATE NOT NULL,
  id_obra INTEGER NOT NULL,
  PRIMARY KEY (id_restauracao),
  FOREIGN KEY (id_obra) REFERENCES OBRA (id_obra)
);

-- inserir dados nas tabelas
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

INSERT INTO OBRA VALUES 
(101, 'O Grito', 1893, 'Não disponível', 1),
(102, 'Mona Lisa', 1503, 'Em restauração', 2),
(103, 'O Nascimento de Vênus', 1485, 'Não disponível', 3),
(104, 'Autorretrato com Chapéu de Feltro Cinza', 1887, 'Disponível', 4);