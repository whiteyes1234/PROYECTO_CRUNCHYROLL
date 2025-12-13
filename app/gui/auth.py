import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from app.gui.anime import AnimeSelector
import pyodbc

class LoginApp:
    def __init__(self, root, conexion):
        self.root = root
        self.conexion = conexion  # Usar la conexión pasada desde el main
        
        # Verificar si la conexión es válida
        if not self.conexion:
            messagebox.showerror("Error de Conexión", "No se pudo conectar a la base de datos")
            return

        self.root.title("Iniciar Sesión")
        self.root.geometry("1000x600")

        self.fondo_imagen = Image.open("imagenes/fondo_imagen.jpg")
        self.fondo = ImageTk.PhotoImage(self.fondo_imagen)
        self.label_fondo = tk.Label(self.root, image=self.fondo)
        self.label_fondo.place(relwidth=1, relheight=1)

        self.root.bind("<Configure>", self.redimensionar_imagen)

        self.frame_logo = tk.Frame(root, bg='snow')
        self.frame_logo.place(relx=0.02, rely=0.05, anchor=tk.NW)

        imagen_logo = Image.open("imagenes/crunchyroll_logo.png")
        imagen_logo = imagen_logo.resize((100, 50), Image.LANCZOS)
        self.logo = ImageTk.PhotoImage(imagen_logo)

        self.label_logo = tk.Label(self.frame_logo, image=self.logo, bg='snow')
        self.label_logo.pack(side=tk.LEFT)

        self.label_crunchyroll = tk.Label(self.frame_logo,
                                          text="CRUNCHYROLL",
                                          font=("Arial", 30, "bold"),
                                          fg="DarkOrange1", bg='snow')
        self.label_crunchyroll.pack(side=tk.LEFT)

        self.marco_login = tk.Frame(root, bg='snow')
        self.marco_login.place(relx=0.25, rely=0.5, anchor=tk.CENTER)

        self.titulo = tk.Label(self.marco_login, text="ACCEDER", font=("Arial", 24, "bold"), fg='gray10', bg='ghost white')
        self.titulo.grid(row=0, columnspan=2, pady=(20, 20))

        self.entrada_usuario = tk.Entry(self.marco_login, width=20, font=("Arial", 18), fg='gray10', bg='ghost white', bd=0)
        self.entrada_usuario.insert(0, "Usuario")
        self.entrada_usuario.grid(row=2, padx=(50, 50), pady=(0, 10))
        self.entrada_usuario.bind('<FocusIn>', self.on_entry_click_user)
        self.entrada_usuario.bind('<FocusOut>', self.on_focusout_user)

        self.canvas_usuario = tk.Canvas(self.marco_login, height=2, width=257, bg='ghost white', bd=0, highlightthickness=0)
        self.canvas_usuario.create_line(0, 0, 200, 0, fill="gray10", width=2)
        self.canvas_usuario.grid(row=3, column=0, columnspan=2, pady=(0, 10))

        self.entrada_contrasena = tk.Entry(self.marco_login, width=20, font=("Arial", 18), fg='gray10', bg='ghost white', show='', bd=0)
        self.entrada_contrasena.insert(0, "Contraseña")
        self.entrada_contrasena.grid(row=5, pady=(0, 10))
        self.entrada_contrasena.bind('<FocusIn>', self.on_entry_click_pass)
        self.entrada_contrasena.bind('<FocusOut>', self.on_focusout_pass)
        self.entrada_contrasena.bind('<KeyRelease>', self.on_password_keyrelease)

        self.canvas_contrasena = tk.Canvas(self.marco_login, height=2, width=257, bg='ghost white', bd=0, highlightthickness=0)
        self.canvas_contrasena.create_line(0, 0, 200, 0, fill="gray10", width=2)
        self.canvas_contrasena.grid(row=6, column=0, columnspan=2, pady=(0, 10))

        self.boton_login = tk.Button(self.marco_login, text="Iniciar Sesión", command=self.autenticar, font=("Arial", 18), fg='gray10', bg='ghost white')
        self.boton_login.grid(row=7, column=0, columnspan=2, pady=20)

        self.boton_crear_cuenta = tk.Button(self.marco_login, text="Crear Cuenta", command=self.abrir_ventana_registro, font=("Arial", 14), fg='gray10', bg='ghost white')
        self.boton_crear_cuenta.grid(row=8, column=0, columnspan=2)

    def redimensionar_imagen(self, event):
        nueva_imagen = self.fondo_imagen.resize((event.width, event.height), Image.LANCZOS)
        self.fondo = ImageTk.PhotoImage(nueva_imagen)
        self.label_fondo.config(image=self.fondo)
        self.label_fondo.image = self.fondo

    def on_entry_click_user(self, event):
        if self.entrada_usuario.get() == "Usuario":
            self.entrada_usuario.delete(0, tk.END)
            self.entrada_usuario.config(fg='grey10')

    def on_focusout_user(self, event):
        if self.entrada_usuario.get() == "":
            self.entrada_usuario.insert(0, "Usuario")
            self.entrada_usuario.config(fg='gray10')

    def on_entry_click_pass(self, event):
        if self.entrada_contrasena.get() == "Contraseña":
            self.entrada_contrasena.delete(0, tk.END)
            self.entrada_contrasena.config(fg='grey10', show='*')

    def on_focusout_pass(self, event):
        if self.entrada_contrasena.get() == "":
            self.entrada_contrasena.insert(0, "Contraseña")
            self.entrada_contrasena.config(fg='gray10', show='')

    def on_password_keyrelease(self, event):
        if self.entrada_contrasena.get() != "Contraseña":
            self.entrada_contrasena.config(show='*')

    def autenticar(self):
        if not self.conexion:
            messagebox.showerror("Error", "No hay conexión a la base de datos")
            return

        usuario = self.entrada_usuario.get()
        contrasena = self.entrada_contrasena.get()

        if usuario == "Usuario" or contrasena == "Contraseña":
            messagebox.showerror("Error", "Ingrese sus credenciales")
            return

        try:
            cursor = self.conexion.cursor()
            consulta = "SELECT * FROM Usuarios WHERE nombre_usuario = ? AND contrasena = ?"
            cursor.execute(consulta, (usuario, contrasena))
            usuario_encontrado = cursor.fetchone()

            if usuario_encontrado:
                self.root.withdraw()
                AnimeSelector(self.root, self.conexion, usuario)
            else:
                messagebox.showerror("Error", "Usuario o contraseña incorrectos")
            cursor.close()
        except pyodbc.Error as e:
            messagebox.showerror("Error de Base de Datos", f"Error al autenticar: {str(e)}")

    def abrir_ventana_registro(self):
        self.ventana_registro = tk.Toplevel(self.root)
        self.ventana_registro.title("Crear Cuenta - Crunchyroll")
        self.ventana_registro.geometry("400x400")
        CrearCuentaApp(self.ventana_registro, self.conexion)

class CrearCuentaApp:
    def __init__(self, master, conexion):
        self.master = master
        self.master.title("Crear Cuenta - Crunchyroll")
        self.conn = conexion
        self.cursor = self.conn.cursor()
        self.crear_widgets()

    def crear_widgets(self):
        self.label_nombre_usuario = tk.Label(self.master, text="Nombre de Usuario:")
        self.label_nombre_usuario.pack()
        self.entry_nombre_usuario = tk.Entry(self.master)
        self.entry_nombre_usuario.pack()

        self.label_nickname = tk.Label(self.master, text="Nickname:")
        self.label_nickname.pack()
        self.entry_nickname = tk.Entry(self.master)
        self.entry_nickname.pack()

        self.label_contrasena = tk.Label(self.master, text="Contraseña:")
        self.label_contrasena.pack()
        self.entry_contrasena = tk.Entry(self.master, show="*")
        self.entry_contrasena.pack()

        self.label_correo = tk.Label(self.master, text="Correo Electrónico:")
        self.label_correo.pack()
        self.entry_correo = tk.Entry(self.master)
        self.entry_correo.pack()

        self.boton_crear_cuenta = tk.Button(self.master, text="Crear Cuenta", command=self.crear_cuenta)
        self.boton_crear_cuenta.pack()

    def crear_cuenta(self):
        nombre_usuario = self.entry_nombre_usuario.get()
        nickname = self.entry_nickname.get()
        contrasena = self.entry_contrasena.get()
        correo_electronico = self.entry_correo.get()

        if not nombre_usuario or not nickname or not contrasena or not correo_electronico:
            messagebox.showerror("Error", "Por favor ingrese todos los campos.")
            return

        self.cursor.execute("SELECT * FROM Usuarios WHERE nickname = ?", (nickname,))
        if self.cursor.fetchone():
            messagebox.showerror("Error", "El nickname ya está en uso.")
            return

        try:
            self.cursor.execute(
                "INSERT INTO Usuarios (nombre_usuario, nickname, contrasena, correo_electronico) VALUES (?, ?, ?, ?)",
                (nombre_usuario, nickname, contrasena, correo_electronico)
            )
            self.conn.commit()
            messagebox.showinfo("Éxito", "Cuenta creada correctamente.")
            self.master.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"Error al crear cuenta: {e}")