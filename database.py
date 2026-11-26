import sqlite3
DB_NAME = "atelie.db"

def conectar():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def inicializar_banco():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ARTISTA (
            id_artista INTEGER NOT NULL,
            nome VARCHAR(100) NOT NULL,
            contato VARCHAR(50),
            PRIMARY KEY (id_artista)
        );
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS OBRA (
            id_obra INTEGER NOT NULL,
            titulo VARCHAR(50) NOT NULL,
            ano_criacao INTEGER,
            status VARCHAR(25) NOT NULL DEFAULT 'Em fila',
            id_artista INTEGER,
            PRIMARY KEY (id_obra),
            FOREIGN KEY (id_artista) REFERENCES ARTISTA (id_artista)
        );
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS CLIENTE (
            id_cliente INTEGER NOT NULL,
            nome VARCHAR(100) NOT NULL,
            contato VARCHAR(50) NOT NULL,
            PRIMARY KEY (id_cliente)
        );
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS VENDA (
            id_venda INTEGER NOT NULL,
            data_venda DATE NOT NULL,
            id_cliente INTEGER NOT NULL,
            id_obra INTEGER NOT NULL,
            PRIMARY KEY (id_venda),
            FOREIGN KEY (id_cliente) REFERENCES CLIENTE (id_cliente),
            FOREIGN KEY (id_obra) REFERENCES OBRA (id_obra)
        );
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS RESTAURACAO (
            id_restauracao INTEGER NOT NULL,
            data_rest DATE NOT NULL,
            id_obra INTEGER NOT NULL,
            PRIMARY KEY (id_restauracao),
            FOREIGN KEY (id_obra) REFERENCES OBRA (id_obra)
        );
    """)
    cursor.execute("SELECT COUNT(*) FROM ARTISTA;")
    total_artistas = cursor.fetchone()[0]
    if total_artistas == 0:
        cursor.execute("""
            INSERT INTO ARTISTA (id_artista, nome, contato) VALUES
            (1, 'Edward Munch', NULL),
            (2, 'Leonardo da Vinci', NULL),
            (3, 'Sandro Botticelli', NULL),
            (4, 'Vincent van Gogh', NULL);
        """)
        cursor.execute("""
            INSERT INTO CLIENTE (id_cliente, nome, contato) VALUES
            (1, 'Museu Nacional', '(47) 21982000'),
            (2, 'Museu do Louvre', '(33) 140205317'),
            (3, 'Galleria degli Uffizi', '(39) 055294883'),
            (4, 'Museu Van Gogh', '(31) 205705200');
        """)
        cursor.execute("""
            INSERT INTO OBRA (id_obra, titulo, ano_criacao, status, id_artista) VALUES
            (101, 'O Grito', 1893, 'Não disponível', 1),
            (102, 'Mona Lisa', 1503, 'Em restauração', 2),
            (103, 'O Nascimento de Vênus', 1485, 'Não disponível', 3),
            (104, 'Autorretrato com Chapéu de Feltro Cinza', 1887, 'Disponível', 4);
        """)
    conn.commit()
    conn.close()

def listar_obras():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT
            O.id_obra,
            O.titulo,
            O.ano_criacao,
            O.status,
            COALESCE(A.nome, 'Sem artista') AS artista
        FROM OBRA O
        LEFT JOIN ARTISTA A ON O.id_artista = A.id_artista
        ORDER BY O.id_obra ASC;
    """)
    linhas = cursor.fetchall()
    conn.close()
    return linhas

def listar_artistas():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id_artista, nome
        FROM ARTISTA
        ORDER BY id_artista ASC;
    """)
    artistas = cursor.fetchall()
    conn.close()
    return artistas

def adicionar_obra(id_obra, titulo, ano_criacao, status, id_artista):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO OBRA (id_obra, titulo, ano_criacao, status, id_artista)
        VALUES (?, ?, ?, ?, ?);
        """,
        (id_obra, titulo, ano_criacao, status, id_artista),
    )
    conn.commit()
    conn.close()