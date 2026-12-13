PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS Artista (
    id_artista INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    contato TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS Cliente (
    id_cliente INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    contato TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS Venda (
    id_venda INTEGER PRIMARY KEY AUTOINCREMENT,
    data_venda TEXT NOT NULL,
    id_cliente INTEGER NOT NULL,
    FOREIGN KEY (id_cliente) REFERENCES Cliente(id_cliente)
);

CREATE TABLE IF NOT EXISTS Obra (
    id_obra INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    ano_criacao INTEGER NOT NULL,
    status TEXT NOT NULL DEFAULT 'Disponível',
    id_artista INTEGER NOT NULL,
    id_venda INTEGER,
    FOREIGN KEY (id_artista) REFERENCES Artista(id_artista),
    FOREIGN KEY (id_venda) REFERENCES Venda(id_venda)
);

CREATE TABLE IF NOT EXISTS Restauracao (
    id_rest INTEGER PRIMARY KEY AUTOINCREMENT,
    data_rest TEXT NOT NULL,
    id_obra INTEGER NOT NULL,
    FOREIGN KEY (id_obra) REFERENCES Obra(id_obra)
);