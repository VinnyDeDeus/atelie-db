PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS Obra (
    id_obra INTEGER NOT NULL,
    titulo VARCHAR(50) NOT NULL,
    ano_criacao INTEGER NOT NULL,
    status VARCHAR(50) NOT NULL DEFAULT 'Disponível'
        CHECK (status IN ('Disponível', 'Em restauração', 'Não disponível')),
    id_artista INTEGER NOT NULL,
    id_venda INTEGER,
    PRIMARY KEY (id_obra),
    FOREIGN KEY (id_artista) REFERENCES Artista(id_artista),
    FOREIGN KEY (id_venda) REFERENCES Venda(id_venda)
);

CREATE TABLE IF NOT EXISTS Artista (
    id_artista INTEGER NOT NULL,
    nome VARCHAR(50) NOT NULL,
    contato VARCHAR(50),
    PRIMARY KEY (id_artista)
);

CREATE TABLE IF NOT EXISTS Cliente (
    id_cliente INTEGER NOT NULL,
    nome VARCHAR(50) NOT NULL,
    contato VARCHAR(50) NOT NULL,
    PRIMARY KEY (id_cliente)
);

CREATE TABLE IF NOT EXISTS Venda (
    id_venda INTEGER NOT NULL,
    data_venda VARCHAR(50) NOT NULL,
    id_cliente INTEGER NOT NULL,
    PRIMARY KEY (id_venda),
    FOREIGN KEY (id_cliente) REFERENCES Cliente(id_cliente)
);

CREATE TABLE IF NOT EXISTS Restauracao (
    id_rest INTEGER NOT NULL,
    data_rest VARCHAR(50) NOT NULL,
    id_obra INTEGER NOT NULL,
    PRIMARY KEY (id_rest),
    FOREIGN KEY (id_obra) REFERENCES Obra(id_obra)
);
