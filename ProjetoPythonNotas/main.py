import tkinter as tk
from tkinter import ttk, messagebox
from database import SistemaNotasDB

class SistemaNotas:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Notas")
        self.root.geometry("600x500")

        self.db = SistemaNotasDB()
        self.db.criar_tabela()

        tk.Label(root, text="Nome").pack()
        self.ent_nome = tk.Entry(root)
        self.ent_nome.pack()

        tk.Label(root, text="Nota").pack()
        self.ent_nota = tk.Entry(root)
        self.ent_nota.pack()

        self.id_em_edicao = None

        frame = tk.Frame(root)
        frame.pack(pady=10)

        tk.Button(frame, text="Cadastrar", command=self.cadastrar).pack(side="left")
        tk.Button(frame, text="Buscar", command=self.buscar).pack(side="left")
        tk.Button(frame, text="Editar", command=self.carregar).pack(side="left")
        tk.Button(frame, text="Salvar", command=self.salvar).pack(side="left")
        tk.Button(frame, text="Excluir", command=self.excluir).pack(side="left")

        self.tree = ttk.Treeview(root, columns=("ID","Nome","Nota"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Nome", text="Nome")
        self.tree.heading("Nota", text="Nota")
        self.tree.pack(fill="both", expand=True)

        self.listar()

    def cadastrar(self):
        self.db.inserir_aluno(self.ent_nome.get(), self.ent_nota.get())
        self.limpar()
        self.listar()

    def listar(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for aluno in self.db.listar_alunos():
            self.tree.insert("", tk.END, values=aluno)

    def buscar(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for aluno in self.db.buscar_aluno(self.ent_nome.get()):
            self.tree.insert("", tk.END, values=aluno)

    def carregar(self):
        item = self.tree.selection()
        if not item:
            return
        dados = self.tree.item(item)["values"]
        self.id_em_edicao = dados[0]
        self.ent_nome.delete(0, tk.END)
        self.ent_nome.insert(0, dados[1])
        self.ent_nota.delete(0, tk.END)
        self.ent_nota.insert(0, dados[2])

    def salvar(self):
        if self.id_em_edicao:
            self.db.atualizar_aluno(self.id_em_edicao, self.ent_nome.get(), self.ent_nota.get())
            self.id_em_edicao = None
            self.limpar()
            self.listar()

    def excluir(self):
        item = self.tree.selection()
        if not item:
            return
        dados = self.tree.item(item)["values"]
        self.db.deletar_aluno(dados[0])
        self.listar()

    def limpar(self):
        self.ent_nome.delete(0, tk.END)
        self.ent_nota.delete(0, tk.END)

root = tk.Tk()
app = SistemaNotas(root)
root.mainloop()
