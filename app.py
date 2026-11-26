import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk
from database import adicionar_obra, inicializar_banco, listar_artistas, listar_obras

class AtelieApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Ateliê - Gerenciamento de Obras")
        self.root.geometry("820x520")

        inicializar_banco()
        self.montar_interface()
        self.carregar_artistas()
        self.atualizar_tabela()
    def montar_interface(self):
        # Cadastrar nova obra
        frame_form = ttk.LabelFrame(self.root, text="Adicionar Nova Obra", padding=12)
        frame_form.pack(fill="x", padx=12, pady=10)

        ttk.Label(frame_form, text="ID Obra:").grid(row=0, column=0, sticky="w", padx=4, pady=4)
        self.entry_id = ttk.Entry(frame_form, width=10)
        self.entry_id.grid(row=0, column=1, sticky="w", padx=4, pady=4)

        ttk.Label(frame_form, text="Título:").grid(row=0, column=2, sticky="w", padx=4, pady=4)
        self.entry_titulo = ttk.Entry(frame_form, width=32)
        self.entry_titulo.grid(row=0, column=3, sticky="w", padx=4, pady=4)

        ttk.Label(frame_form, text="Ano Criação:").grid(row=0, column=4, sticky="w", padx=4, pady=4)
        self.entry_ano = ttk.Entry(frame_form, width=10)
        self.entry_ano.grid(row=0, column=5, sticky="w", padx=4, pady=4)

        ttk.Label(frame_form, text="Status:").grid(row=1, column=0, sticky="w", padx=4, pady=4)
        self.combo_status = ttk.Combobox(
            frame_form,
            values=["", "Em fila", "Disponível", "Em restauração", "Não disponível"],
            width=18,
        )
        self.combo_status.set("Em fila")
        self.combo_status.grid(row=1, column=1, sticky="w", padx=4, pady=4)

        ttk.Label(frame_form, text="Artista:").grid(row=1, column=2, sticky="w", padx=4, pady=4)
        self.combo_artista = ttk.Combobox(frame_form, state="readonly", width=30)
        self.combo_artista.grid(row=1, column=3, sticky="w", padx=4, pady=4)

        btn_salvar = ttk.Button(frame_form, text="Salvar Obra", command=self.salvar_obra)
        btn_salvar.grid(row=1, column=5, padx=8, pady=4)

        frame_lista = ttk.LabelFrame(self.root, text="Obras Cadastradas", padding=12)
        frame_lista.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        colunas = ("id_obra", "titulo", "ano_criacao", "status", "artista")
        self.tree = ttk.Treeview(frame_lista, columns=colunas, show="headings", height=12)

        self.tree.heading("id_obra", text="ID")
        self.tree.heading("titulo", text="Título")
        self.tree.heading("ano_criacao", text="Ano")
        self.tree.heading("status", text="Status")
        self.tree.heading("artista", text="Artista")

        self.tree.column("id_obra", width=70, anchor="center")
        self.tree.column("titulo", width=270, anchor="w")
        self.tree.column("ano_criacao", width=80, anchor="center")
        self.tree.column("status", width=140, anchor="w")
        self.tree.column("artista", width=200, anchor="w")

        scrollbar = ttk.Scrollbar(frame_lista, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    def carregar_artistas(self):
        artistas = listar_artistas()
        self.mapa_artistas = {f"{id_a} - {nome}": id_a for id_a, nome in artistas}
        self.mapa_artistas["Sem artista"] = None
        self.combo_artista["values"] = list(self.mapa_artistas.keys())
        if artistas:
            self.combo_artista.current(0)
    def atualizar_tabela(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for obra in listar_obras():
            ano_exibido = obra[2] if obra[2] is not None else "-"
            self.tree.insert("", "end", values=(obra[0], obra[1], ano_exibido, obra[3], obra[4]))
    def salvar_obra(self):
        id_texto = self.entry_id.get().strip()
        titulo = self.entry_titulo.get().strip()
        ano_texto = self.entry_ano.get().strip()
        status_texto = self.combo_status.get().strip()
        artista_chave = self.combo_artista.get()
        if not id_texto or not titulo:
            messagebox.showwarning("Atenção", "Preencha pelo menos o ID e o título da obra.")
            return
        try:
            id_obra = int(id_texto)
            ano_criacao = int(ano_texto) if ano_texto else None
        except ValueError:
            messagebox.showerror("Erro de formato", "ID da obra e Ano de criação devem ser números inteiros.")
            return
        id_artista = self.mapa_artistas.get(artista_chave)
        try:
            if status_texto:
                adicionar_obra(id_obra, titulo, ano_criacao, status_texto, id_artista)
            else:
                conn_sql = (
                    "INSERT INTO OBRA (id_obra, titulo, ano_criacao, id_artista) VALUES (?, ?, ?, ?);"
                )
                import sqlite3
                from database import conectar
                conn = conectar()
                conn.execute(conn_sql, (id_obra, titulo, ano_criacao, id_artista))
                conn.commit()
                conn.close()
            messagebox.showinfo("Sucesso", "Obra adicionada ao banco de dados!")
            self.entry_id.delete(0, tk.END)
            self.entry_titulo.delete(0, tk.END)
            self.entry_ano.delete(0, tk.END)
            self.combo_status.set("Em fila")
            self.atualizar_tabela()
        except sqlite3.IntegrityError as erro:
            messagebox.showerror("Erro de integridade SQL", f"Não foi possível inserir a obra:\n{erro}")
        except sqlite3.Error as erro:
            messagebox.showerror("Erro SQL", f"Falha ao executar comando SQL:\n{erro}")

if __name__ == "__main__":
    root = tk.Tk()
    app = AtelieApp(root)
    root.mainloop()