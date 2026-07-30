from services.user_service import UserService
import tkinter as tk
from tkinter import ttk

class AppWindow(tk.Tk):
    def __init__(self, service: UserService) -> None:
        super().__init__()
        # Inyección del servicio
        self.service = service

        # Config de mi app
        self.title("Tkinter con POO + Capas")
        self.geometry("500x500")

        # Creación de widgets
        self.create_widget()

    def create_widget(self):
        """Inicializa todos los widgets"""

        self.render_entries()

        self.button = tk.Button(
            self, text="Ingresa un usuario", command=self.create_new_user)
        self.button.pack()

        self.create_data_table()
        self.render_data_table()

    def render_entries(self):
        """Renderiza los campos de entradas y las etiquetas de texto"""
        label_fname = tk.Label(self, text="Ingresa tu nombre")
        label_fname.pack()

        self.entry_fname = tk.Entry(self)
        self.entry_fname.pack()

        label_lname = tk.Label(self, text="Ingresa tu apellido")
        label_lname.pack()

        self.entry_lname = tk.Entry(self)
        self.entry_lname.pack()

        label_age = tk.Label(self, text="Ingresa tu edad")
        label_age.pack()

        self.entry_age = tk.Entry(self)
        self.entry_age.pack()

        label_email = tk.Label(self, text="Ingresa tu correo")
        label_email.pack()

        self.entry_email = tk.Entry(self)
        self.entry_email.pack()

    def clear_entries(self):
        """Limpia todos los campos de entrada"""
        # El método .delete() elimina desde el principio hasta el fin
        self.entry_fname.delete(0, "end")
        self.entry_lname.delete(0, "end")
        self.entry_age.delete(0, "end")
        self.entry_email.delete(0, "end")

        self.entry_fname.focus()

    def create_new_user(self):
        """Crea un nuevo usuario"""
        fname = self.entry_fname.get()
        lname = self.entry_lname.get()
        age = self.entry_age.get()
        email = self.entry_email.get()

        # Llama al servicio para crear un nuevo usuario
        self.service.create_one(fname, lname, int(age), email)

        # Luego de crear un usuario actualliza la tabla
        self.render_data_table()

        # Limpia los campos de entrada y estable el focus en el primer campo de entrada
        self.clear_entries()

    def create_data_table(self):
        """Crea y configura la tabla"""
        self.tree = ttk.Treeview(self, columns=(
            "fname", "lname", "age", "email"), show="headings")

        self.tree.column("fname", anchor="center", width=100)
        self.tree.column("lname", anchor="center", width=100)
        self.tree.column("age", anchor="center", width=50)
        self.tree.column("email", anchor="center", width=230)

        self.tree.heading("fname", text="Nombre")
        self.tree.heading("lname", text="Apellido")
        self.tree.heading("age", text="Edad")
        self.tree.heading("email", text="Email")

        self.tree.pack()

    def render_data_table(self):
        """Renderiza y limpia la tabla"""
        users = self.service.find_all()

        # Limpiamos nuestra tabla antes de insertar los registros
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Renderizo los registros en mi tabla
        for user in users:
            self.tree.insert("", "end", values=(
                user.fname, user.lname, user.age, user.email))
