
import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageTk
import os

class AnimeDetailWindow:
    def __init__(self, parent, conexion, anime_nombre, indice):
        self.parent = parent
        self.conexion = conexion
        self.anime_nombre = anime_nombre
        self.indice = indice

        self.ventana = tk.Toplevel(parent)
        self.ventana.title(f"Informacion de {anime_nombre}")
        self.ventana.geometry("600x400")
        self.ventana.iconbitmap("iconos/icono.ico")

        self.cargar_fondo()

        anime_info = self.obtener_info_anime()

        if anime_info:
            tk.Label(self.ventana, text=anime_info["titulo"], font=("Arial", 24, "bold")).pack(pady=10)
            tk.Label(self.ventana, text=f"Genero: {anime_info['genero']}", font=("Arial", 16)).pack(pady=5)
            tk.Label(self.ventana, text=f"Temporadas: {anime_info['temporadas']}", font=("Arial", 16)).pack(pady=5)
            tk.Label(self.ventana, text=f"Capitulos: {anime_info['capitulos']}", font=("Arial", 16)).pack(pady=5)
            tk.Label(self.ventana, text=f"Sinopsis: {anime_info['sinopsis']}", font=("Arial", 12), wraplength=500, justify="left").pack(pady=10)
        else:
            tk.Label(self.ventana, text="No se pudo cargar la informacion del anime.", font=("Arial", 16), fg="red").pack(pady=20)

    def cargar_fondo(self):
        try:
            ruta_imagen = os.path.join("paneles", f"panel{self.indice}.jpg")
            imagen_fondo = Image.open(ruta_imagen)
            imagen_fondo = imagen_fondo.resize((self.ventana.winfo_width(), self.ventana.winfo_height()), Image.LANCZOS)
            fondo = ImageTk.PhotoImage(imagen_fondo)
            label_fondo = tk.Label(self.ventana, image=fondo)
            label_fondo.place(relwidth=1, relheight=1)
            label_fondo.image = fondo
            self.ventana.bind("<Configure>", lambda event: self.redimensionar_fondo(ruta_imagen, label_fondo))
        except IOError:
            print(f"No se pudo cargar la imagen {ruta_imagen}")

    def redimensionar_fondo(self, ruta_imagen, label_fondo):
        try:
            ancho = self.ventana.winfo_width()
            alto = self.ventana.winfo_height()
            imagen_fondo = Image.open(ruta_imagen)
            imagen_fondo = imagen_fondo.resize((ancho, alto), Image.LANCZOS)
            fondo = ImageTk.PhotoImage(imagen_fondo)
            label_fondo.config(image=fondo)
            label_fondo.image = fondo
        except IOError:
            print(f"No se pudo redimensionar la imagen {ruta_imagen}")

    def obtener_info_anime(self):
        try:
            cursor = self.conexion.cursor()
            consulta = "SELECT titulo, genero, temporadas, capitulos, sinopsis FROM Animes WHERE titulo = ?"
            cursor.execute(consulta, (self.anime_nombre,))
            resultado = cursor.fetchone()
            if resultado:
                return {
                    "titulo": resultado[0],
                    "genero": resultado[1],
                    "temporadas": resultado[2],
                    "capitulos": resultado[3],
                    "sinopsis": resultado[4]
                }
        except Exception as e:
            print(f"Error al obtener informacion del anime {self.anime_nombre}: {e}")
        return None


class AnimeSelector:
    def __init__(self, login_window, conexion, nombre_usuario):
        self.conexion = conexion
        self.login_window = login_window
        self.nombre_usuario=nombre_usuario
        self.id_usuario = None
        self.ventana = tk.Toplevel(login_window)
        self.ventana.title("Menu")
        self.ventana.geometry("1200x800")
        self.ventana.iconbitmap("iconos/icono.ico")
        self.ventana.config(bg="white")

        self.barra_info = tk.Frame(self.ventana, bg="darkorange1", width=400)
        self.barra_info.pack(fill="y", side="left")

        self.frame_info = tk.Frame(self.barra_info, bg="darkorange1")
        self.frame_info.pack(expand=True, fill="both")

        self.info_label = tk.Label(self.frame_info, text="Bienvenido", fg="white", font=("Arial", 16, "bold"), bg="darkorange1")
        self.info_label.pack(pady=20)

        self.info_usuario_label = tk.Label(self.frame_info, text="", fg="white", font=("Arial", 12), bg="darkorange1")
        self.info_usuario_label.pack(pady=10)

        self.obtener_datos_usuario()
        self.crear_botones()

        self.area_dibujo = tk.Canvas(self.ventana, width=950, height=750, bg="white", bd=0, highlightthickness=0)
        self.area_dibujo.pack(pady=20, side="right")

        self.posiciones = [(200, 120), (450, 120), (700, 120), 
                           (200, 340), (450, 340), (700, 340), 
                           (200, 550), (450, 550), (700, 550)]

        self.textos = [
            "Kimetsu no Yaiba", 
            "One Piece", 
            "Dragon Ball Super", 
            "Dan da dan", 
            "Boku no Hero Academia", 
            "Tensei Shitara Slime Datta Ken", 
            "Jujutsu Kaisen", 
            "Naruto", 
            "Arifureta"
        ]

        self.ruta_imagenes = "imagenes"
        
        self.cargar_imagenes()
        self.dibujar_contenido()

    def obtener_datos_usuario(self):
        cursor = self.conexion.cursor()
        # ← CAMBIO: Agregar id_usuario a la consulta
        cursor.execute("SELECT id_usuario, nombre_usuario, nickname, correo_electronico FROM Usuarios WHERE nombre_usuario = ?", (self.nombre_usuario,))
        usuario_data = cursor.fetchone()

        if usuario_data:
            self.id_usuario = usuario_data[0]  
            nombre_usuario = usuario_data[1]  
            nickname = usuario_data[2]         
            correo = usuario_data[3]            
            self.info_label.config(text=f"Bienvenido, {nombre_usuario}")
            self.info_usuario_label.config(text=f"Nickname: {nickname}\nCorreo: {correo}")
        else:
            self.info_label.config(text="Usuario no encontrado")
            self.info_usuario_label.config(text="")

    def cargar_imagenes(self):
        self.imagenes = []
        for i in range(1, 10):
            img_path = os.path.join(self.ruta_imagenes, f"imagen{i}.jpg")
            try:
                img = Image.open(img_path)
                img = img.resize((150, 180))
                img_tk = ImageTk.PhotoImage(img)
                self.imagenes.append(img_tk)
            except IOError:
                print(f"Error al cargar la imagen {img_path}")

    def abrir_ventana_principal(self, texto, indice):
        AnimeDetailWindow(self.ventana, self.conexion, texto, indice)

    def dibujar_contenido(self):
        for indice, (x, y) in enumerate(self.posiciones, start=1):
            texto = self.textos[indice-1]
            imagen = self.imagenes[indice-1]
            self.area_dibujo.create_image(x, y, image=imagen, tags=f"imagen_{indice}")
            self.area_dibujo.create_text(x, y + 100, text=texto, font=("Arial", 12, "bold"), tags=f"texto_{indice}")
            self.area_dibujo.tag_bind(f"texto_{indice}", "<Button-1>", lambda event, txt=texto, idx=indice: self.abrir_ventana_principal(txt, idx))

    def crear_botones(self):
        frame_botones = tk.Frame(self.barra_info, bg="darkorange1")
        frame_botones.pack(side="bottom", fill="y", pady=20)

        boton_consultas = tk.Button(frame_botones, text="Consultas", bg="darkorange3", fg="white", font=("Arial", 14), command=self.abrir_ventana_consultas)
        boton_consultas.pack(pady=10, padx=10, fill="x")    

        boton_configuracion = tk.Button(frame_botones, text="Configuracion", bg="darkorange3", fg="white", font=("Arial", 14), command=self.mostrar_configuracion)
        boton_configuracion.pack(pady=10, padx=10, fill="x")

        boton_cerrar_sesion = tk.Button(frame_botones, text="Cerrar Sesion", bg="darkorange3", fg="white", font=("Arial", 14), command=self.cerrar_sesion)
        boton_cerrar_sesion.pack(pady=10, padx=10, fill="x")

    def abrir_ventana_consultas(self):
        ventana_consultas = tk.Toplevel(self.ventana)
        ventana_consultas.title("Mis Consultas")
        ventana_consultas.geometry("800x650")
        ventana_consultas.config(bg="darkorange1")
        ventana_consultas.minsize(700, 600)

        # ========== SECCIÓN SUPERIOR: ENVIAR NUEVA CONSULTA ==========
        frame_superior = tk.Frame(ventana_consultas, bg="darkorange1", padx=20, pady=20)
        frame_superior.pack(fill="x")

        tk.Label(frame_superior, text="Enviar Nueva Consulta", 
                font=("Arial", 16, "bold"), bg="darkorange1", fg="white").pack(pady=5)

        texto_consulta = tk.Text(frame_superior, width=60, height=4, 
                                font=("Arial", 11), wrap=tk.WORD)
        texto_consulta.pack(pady=10)

        def enviar_consulta():
            consulta = texto_consulta.get("1.0", tk.END).strip()
            
            if not consulta:
                messagebox.showwarning("Advertencia", "Por favor escriba su consulta.")
                return
            
            try:
                cursor = self.conexion.cursor()
                cursor.execute(
                    "INSERT INTO Consultas (id_usuario, consulta) VALUES (?, ?)",
                    (self.id_usuario, consulta)
                )
                self.conexion.commit()
                cursor.close()
                
                messagebox.showinfo("Éxito", "Su consulta ha sido enviada correctamente.")
                texto_consulta.delete("1.0", tk.END)
                cargar_consultas()
                
            except Exception as e:
                messagebox.showerror("Error", f"Error al enviar consulta: {str(e)}")

        tk.Button(frame_superior, text="Enviar Consulta", command=enviar_consulta,
                bg="darkorange3", fg="white", font=("Arial", 12, "bold"), 
                padx=20).pack(pady=5)

        # ========== SECCIÓN INFERIOR: HISTORIAL DE CONSULTAS ==========
        frame_inferior = tk.Frame(ventana_consultas, bg="darkorange1", padx=20, pady=10)
        frame_inferior.pack(fill="both", expand=True)

        tk.Label(frame_inferior, text="Mis Consultas Anteriores", 
                font=("Arial", 14, "bold"), bg="darkorange1", fg="white").pack(pady=10)

        # Frame contenedor para tabla y botón
        frame_contenedor = tk.Frame(frame_inferior, bg="darkorange1")
        frame_contenedor.pack(fill="both", expand=True)

        # Frame solo para la tabla con scrollbar
        frame_tabla = tk.Frame(frame_contenedor, bg="white")
        frame_tabla.pack(fill="both", expand=True, pady=(0, 10))

        # Crear tabla (Treeview)
        columnas = ("ID", "Fecha", "Consulta")
        tree = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=12)

        tree.heading("ID", text="ID")
        tree.heading("Fecha", text="Fecha")
        tree.heading("Consulta", text="Consulta")

        tree.column("ID", width=50, anchor="center")
        tree.column("Fecha", width=150, anchor="center")
        tree.column("Consulta", width=550)

        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)

        tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Función para cargar consultas
        def cargar_consultas():
            for item in tree.get_children():
                tree.delete(item)
            
            try:
                cursor = self.conexion.cursor()
                cursor.execute("""
                    SELECT id_consulta, fecha_consulta, consulta
                    FROM Consultas
                    WHERE id_usuario = ?
                    ORDER BY fecha_consulta DESC
                """, (self.id_usuario,))
                
                consultas = cursor.fetchall()
                
                for consulta in consultas:
                    id_c = consulta[0]
                    fecha = consulta[1].strftime("%Y-%m-%d %H:%M") if consulta[1] else ""
                    texto = consulta[2][:60] + "..." if len(consulta[2]) > 60 else consulta[2]
                    
                    tree.insert("", "end", values=(id_c, fecha, texto))
                
                cursor.close()
                
            except Exception as e:
                messagebox.showerror("Error", f"Error al cargar consultas: {str(e)}")

        # Función para ver detalle
        def ver_detalle():
            seleccion = tree.selection()
            if not seleccion:
                messagebox.showwarning("Advertencia", "Por favor seleccione una consulta.")
                return
            
            item = tree.item(seleccion[0])
            id_consulta = item["values"][0]
            
            try:
                cursor = self.conexion.cursor()
                cursor.execute("""
                    SELECT consulta, fecha_consulta
                    FROM Consultas
                    WHERE id_consulta = ?
                """, (id_consulta,))
                
                resultado = cursor.fetchone()
                cursor.close()
                
                if resultado:
                    ventana_detalle = tk.Toplevel(ventana_consultas)
                    ventana_detalle.title(f"Detalle Consulta #{id_consulta}")
                    ventana_detalle.geometry("500x300")
                    ventana_detalle.config(bg="white", padx=20, pady=20)
                    
                    tk.Label(ventana_detalle, text=f"Consulta #{id_consulta}", 
                            font=("Arial", 16, "bold"), bg="white").pack(pady=10)
                    
                    tk.Label(ventana_detalle, 
                            text=f"Fecha: {resultado[1].strftime('%Y-%m-%d %H:%M:%S')}", 
                            font=("Arial", 10), bg="white", fg="gray").pack(pady=5)
                    
                    tk.Label(ventana_detalle, text="Contenido:", 
                            font=("Arial", 12, "bold"), bg="white").pack(pady=10, anchor="w")
                    
                    consulta_text = tk.Text(ventana_detalle, height=8, wrap=tk.WORD, 
                                        font=("Arial", 11))
                    consulta_text.insert("1.0", resultado[0])
                    consulta_text.config(state="disabled")
                    consulta_text.pack(fill="both", expand=True, pady=5)
                    
            except Exception as e:
                messagebox.showerror("Error", f"Error al cargar detalle: {str(e)}")

        # Botón ver detalle
        tk.Button(frame_contenedor, text="Ver Detalle Completo", command=ver_detalle,
                bg="darkorange3", fg="white", font=("Arial", 12, "bold"), 
                padx=20, pady=5).pack(pady=10)

        # Cargar consultas al abrir
        cargar_consultas()

    def mostrar_configuracion(self):
        try:
            messagebox.showinfo("Configuracion de la Pagina", "Configuracion de la pagina")
        except Exception as e:
            messagebox.showerror("Error", f"Ha ocurrido un error: {str(e)}")

    def cerrar_sesion(self):
        self.ventana.destroy()
        self.login_window.deiconify()

