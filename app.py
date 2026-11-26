import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk

DB_NAME = "atelie.db"

SQL_SCHEMA = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS ARTISTA (
  id_artista INTEGER NOT NULL,
  nome VARCHAR(100) NOT NULL,
  contato VARCHAR(50),
  PRIMARY KEY (id_artista)
);

CREATE TABLE IF NOT EXISTS OBRA (
  id_obra INTEGER NOT NULL,
  titulo VARCHAR(50) NOT NULL,
  ano_criacao INTEGER,
  status VARCHAR(25) NOT NULL DEFAULT 'Em fila',
  id_artista INTEGER,
  PRIMARY KEY (id_obra),
  FOREIGN KEY (id_artista) REFERENCES ARTISTA (id_artista)
);

CREATE TABLE IF NOT EXISTS CLIENTE (
  id_cliente INTEGER NOT NULL,
  nome VARCHAR(100) NOT NULL,
  contato VARCHAR(50) NOT NULL,
  PRIMARY KEY (id_cliente)
);

CREATE TABLE IF NOT EXISTS VENDA (
  id_venda INTEGER NOT NULL,
  data_venda DATE NOT NULL,
  id_cliente INTEGER NOT NULL,
  id_obra INTEGER NOT NULL,
  PRIMARY KEY (id_venda),
  FOREIGN KEY (id_cliente) REFERENCES CLIENTE (id_cliente),
  FOREIGN KEY (id_obra) REFERENCES OBRA (id_obra)
);

CREATE TABLE IF NOT EXISTS RESTAURACAO (
  id_restauracao INTEGER NOT NULL,
  data_rest DATE NOT NULL,
  id_obra INTEGER NOT NULL,
  PRIMARY KEY (id_restauracao),
  FOREIGN KEY (id_obra) REFERENCES OBRA (id_obra)
);
"""

SQL_SEED_DATA = """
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
"""


def inicializar_banco():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.executescript(SQL_SCHEMA)

        # Popula os dados iniciais apenas se OBRA ainda estiver vazia
        cursor.execute("SELECT COUNT(*) FROM OBRA")
        total_obras = cursor.fetchone()[0]
        if total_obras == 0:
            cursor.executescript(SQL_SEED_DATA)

        conn.commit()


def buscar_artistas():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id_artista, nome FROM ARTISTA ORDER BY id_artista")
        return cursor.fetchall()


def buscar_obras():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT
                o.id_obra,
                o.titulo,
                o.ano_criacao,
                o.status,
                COALESCE(a.nome, 'Sem artista') AS artista
            FROM OBRA o
            LEFT JOIN ARTISTA a ON o.id_artista = a.id_artista
            ORDER BY o.id_obra
            """
        )
        return cursor.fetchall()


class AtelieApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Ateliê - Cadastro e Consulta de Obras")
        self.root.geometry("760x500")
        self.root.padx = 12

        self.artistas = buscar_artistas()
        self.mapa_artistas = {f"{id_a} - {nome}": id_a for id_a, nome in self.artistas}

        self._montar_formulario()
        self._montar_tabela()
        self.atualizar_tabela()

    def _montar_formulario(self):
        frame_form = ttk.LabelFrame(
            self.root, text="Adicionar Nova Obra (SQL INSERT)", padding=12
        )
        frame_form.pack(fill="x", padx=12, pady=10)

        ttk.Label(frame_form, text="ID da Obra:").grid(
            row=0, column=0, sticky="w", padx=(0, 6), pady=4
        )
        self.entry_id = ttk.Entry(frame_form, width=12)
        self.entry_id.grid(row=0, column=1, sticky="w", padx=(0, 16), pady=4)

        ttk.Label(frame_form, text="Título:").grid(
            row=0, column=2, sticky="w", padx=(0, 6), pady=4
        )
        self.entry_titulo = ttk.Entry(frame_form, width=38)
        self.entry_titulo.grid(row=0, column=3, sticky="ew", pady=4)

        ttk.Label(frame_form, text="Ano Criação:").grid(
            row=1, column=0, sticky="w", padx=(0, 6), pady=4
        )
        self.entry_ano = ttk.Entry(frame_form, width=12)
        self.entry_ano.grid(row=1, column=1, sticky="w", padx=(0, 16), pady=4)

        ttk.Label(frame_form, text="Status:").grid(
            row=1, column=2, sticky="w", padx=(0, 6), pady=4
        )
        self.combo_status = ttk.Combobox(
            frame_form,
            values=["Em fila", "Disponível", "Em restauração", "Não disponível"],
            state="readonly",
            width=18,
        )
        self.combo_status.set("Em fila")
        self.combo_status.grid(row=1, column=3, sticky="w", pady=4)

        ttk.Label(frame_form, text="Artista:").grid(
            row=2, column=0, sticky="w", padx=(0, 6), pady=4
        )
        opcoes_artistas = list(self.mapa_artistas.keys())
        self.combo_artista = ttk.Combobox(
            frame_form, values=opcoes_artistas, state="readonly", width=28
        )
        if opcoes_artistas:
            self.combo_artista.current(0)
        self.combo_artista.grid(row=2, column=1, columnspan=2, sticky="w", pady=4)

        btn_salvar = ttk.Button(
            frame_form, text="Inserir Obra", command=self.inserir_obra
        )
        btn_salvar.grid(row=2, column=3, sticky="e", pady=4)

        frame_form.columnconfigure(3, weight=1)

    def _montar_tabela(self):
        frame_lista = ttk.LabelFrame(self.root, text="Obras Cadastradas", padding=12)
        frame_lista.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        colunas = ("id", "titulo", "ano", "status", "artista")
        self.tree = ttk.Treeview(
            frame_lista, columns=colunas, show="headings", height=12
        )

        self.tree.heading("id", text="ID")
        self.tree.heading("titulo", text="Título")
        self.tree.heading("ano", text="Ano")
        self.tree.heading("status", text="Status")
        self.tree.heading("artista", text="Artista")

        self.tree.column("id", width=60, anchor="center")
        self.tree.column("titulo", width=260)
        self.tree.column("ano", width=80, anchor="center")
        self.tree.column("status", width=130, anchor="center")
        self.tree.column("artista", width=180)

        scrollbar = ttk.Scrollbar(
            frame_lista, orient="vertical", command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def inserir_obra(self):
        id_texto = self.entry_id.get().strip()
        titulo = self.entry_titulo.get().strip()
        ano_texto = self.entry_ano.get().strip()
        status = self.combo_status.get().strip() or "Em fila"
        artista_rotulo = self.combo_artista.get()

        if not id_texto.isdigit():
            messagebox.showwarning(
                "Atenção", "Informe um ID numérico válido para a obra (ex.: 105)."
            )
            return

        if not titulo:
            messagebox.showwarning("Atenção", "Informe o título da obra.")
            return

        if len(titulo) > 50:
            messagebox.showwarning(
                "Atenção", "O título deve ter no máximo 50 caracteres."
            )
            return

        ano_criacao = None
        if ano_texto:
            try:
                ano_criacao = int(ano_texto)
            except ValueError:
                messagebox.showwarning(
                    "Atenção",
                    "O ano de criação deve ser um número inteiro (ou ficar vazio).",
                )
                return

        id_obra = int(id_texto)
        id_artista = self.mapa_artistas.get(artista_rotulo)

        sql_insert = """
            INSERT INTO OBRA (id_obra, titulo, ano_criacao, status, id_artista)
            VALUES (?, ?, ?, ?, ?)
        """

        try:
            with sqlite3.connect(DB_NAME) as conn:
                conn.execute("PRAGMA foreign_keys = ON;")
                conn.execute(
                    sql_insert, (id_obra, titulo, ano_criacao, status, id_artista)
                )
                conn.commit()
        except sqlite3.IntegrityError as erro:
            messagebox.showerror(
                "Erro de integridade",
                f"Não foi possível inserir a obra. Verifique se o ID {id_obra} já existe.\n\nDetalhe: {erro}",
            )
            return
        except sqlite3.Error as erro:
            messagebox.showerror(
                "Erro no banco de dados", f"Falha ao executar INSERT:\n{erro}"
            )
            return

        self.limpar_campos()
        self.atualizar_tabela()
        messagebox.showinfo("Sucesso", f"Obra '{titulo}' inserida com sucesso!")

    def limpar_campos(self):
        self.entry_id.delete(0, tk.END)
        self.entry_titulo.delete(0, tk.END)
        self.entry_ano.delete(0, tk.END)
        self.combo_status.set("Em fila")

    def atualizar_tabela(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for obra in buscar_obras():
            id_obra, titulo, ano, status, artista = obra
            ano_exibido = ano if ano is not None else "-"
            self.tree.insert(
                "", tk.END, values=(id_obra, titulo, ano_exibido, status, artista)
            )


if __name__ == "__main__":
    inicializar_banco()
    root = tk.Tk()
    app = AtelieApp(root)
    root.mainloop()
