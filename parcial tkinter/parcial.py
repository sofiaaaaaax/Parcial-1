import tkinter as tk
from tkinter import messagebox
from tkinter import Menu
 
class BibliotecaJuegos(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Gestor de Biblioteca de Juegos")
        self.geometry("600x450")
       
        # Paleta de colores para alternar
        self.colors = ["lightblue", "tan", "lightgreen", "lavender"]
        self.color_index = 0
       
        # Almacena de los juegos
        self.juegos = {}
 
        # Lógica para establecer el icono con manejo de errores
        try:
            self.iconbitmap("python_icon.ico")
        except tk.TclError:
         
            print("No se pudo encontrar el archivo del ícono: python_icon.ico")
 
        self.create_widgets()
        self.create_menu()
 
    def create_widgets(self):
        """Crea y organiza los elementos visuales de la interfaz."""
        main_frame = tk.Frame(self, padx=15, pady=15)
        main_frame.pack(fill=tk.BOTH, expand=True)
 
        # Para añadir juegos
        add_frame = tk.LabelFrame(main_frame, text="Añadir Nuevo Juego", padx=10, pady=10)
        add_frame.pack(fill=tk.X, pady=(0, 20))
 
        tk.Label(add_frame, text="Título del Juego:").pack(pady=(0, 5))
        self.entry_titulo = tk.Entry(add_frame, width=40)
        self.entry_titulo.pack()
 
        tk.Label(add_frame, text="Dificultad:").pack(pady=(10, 5))
        self.entry_dificultad = tk.Entry(add_frame, width=40)
        self.entry_dificultad.pack()
 
        tk.Label(add_frame, text="Personaje principal con el que lo jugaste:").pack(pady=(10, 5))
        self.entry_personaje = tk.Entry(add_frame, width=40)
        self.entry_personaje.pack()
       
        tk.Label(add_frame, text="Plataforma en que lo juegas:").pack(pady=(10, 5))
        self.entry_plataforma = tk.Entry(add_frame, width=40)
        self.entry_plataforma.pack()
 
        tk.Button(add_frame, text="Añadir Juego", command=self.add_juego).pack(pady=10)
 
        # Botón para cambiar el color del fondo
        tk.Button(main_frame, text="Cambiar Color de Fondo", command=self.change_bg_color).pack(pady=10)
 
        # Sección para visualizar y gestionar juegos
        view_frame = tk.LabelFrame(main_frame, text="Juegos Almacenados", padx=10, pady=10)
        view_frame.pack(fill=tk.BOTH, expand=True)
 
        self.juegos_listbox = tk.Listbox(view_frame, width=50, height=10)
        self.juegos_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
       
        # Barra de desplazamiento para la lista
        scrollbar = tk.Scrollbar(view_frame, orient=tk.VERTICAL)
        scrollbar.config(command=self.juegos_listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.juegos_listbox.config(yscrollcommand=scrollbar.set)
       
        # Botón para eliminar
        tk.Button(main_frame, text="Eliminar Juego", command=self.delete_juego).pack(pady=10)
       
        # Mostrar detalles
        self.juegos_listbox.bind('<<ListboxSelect>>', self.show_juego_details)
       
    def create_menu(self):
        """Crea la barra de menú con sus opciones."""
        menubar = Menu(self)
        self.config(menu=menubar)
 
        # Menú ---Inicio---
        menu_inicio = Menu(menubar, tearoff=0)
        menu_inicio.add_command(label="Tutorial de la aplicación", command=self.mostrar_tutorial)
        menu_inicio.add_separator()  # Línea separadora
        menu_inicio.add_command(label="Salir", command=self.quit)
        menubar.add_cascade(label="Inicio", menu=menu_inicio)
       
        # Menú ---Ayuda---
        menu_ayuda = Menu(menubar, tearoff=0)
        menu_ayuda.add_command(label="Funcionalidad 1", command=self.mostrar_funcionalidad1)
        menu_ayuda.add_command(label="Funcionalidad 2", command=self.mostrar_funcionalidad2)
        menubar.add_cascade(label="Ayuda", menu=menu_ayuda)
       
        # Menú ---Acerca de---
        menu_acerca = Menu(menubar, tearoff=0)
        menu_acerca.add_command(label="Acerca de", command=self.mostrar_info)
        menubar.add_cascade(label="Acerca de", menu=menu_acerca)
 
    def add_juego(self):
        """Añade un nuevo juego al diccionario y a la lista."""
        titulo = self.entry_titulo.get().strip()
        dificultad = self.entry_dificultad.get().strip()
        personaje = self.entry_personaje.get().strip()
        plataforma = self.entry_plataforma.get().strip()
       
        if not titulo or not dificultad or not personaje or not plataforma:
            messagebox.showerror("Error", "Todos los campos deben estar llenos.")
            return
 
        if titulo in self.juegos:
            messagebox.showwarning("Advertencia", f"El juego '{titulo}' ya existe. ¡Se actualizará!")
       
        self.juegos[titulo] = [dificultad, personaje, plataforma]
        self.update_juegos_listbox()
       
        messagebox.showinfo("Éxito", f"Juego '{titulo}' añadido correctamente.")
        self.entry_titulo.delete(0, tk.END)
        self.entry_dificultad.delete(0, tk.END)
        self.entry_personaje.delete(0, tk.END)
        self.entry_plataforma.delete(0, tk.END)
 
    def update_juegos_listbox(self):
        """Actualiza la lista visual de juegos."""
        self.juegos_listbox.delete(0, tk.END)
        for titulo in sorted(self.juegos.keys()):
            self.juegos_listbox.insert(tk.END, titulo)
 
    def delete_juego(self):
        """Elimina el juego seleccionado de la lista y del diccionario."""
        try:
            seleccion_index = self.juegos_listbox.curselection()[0]
            titulo_juego = self.juegos_listbox.get(seleccion_index)
 
            if messagebox.askyesno("Eliminar Juego", f"¿Estás seguro de que quieres eliminar '{titulo_juego}'?"):
                del self.juegos[titulo_juego]
                self.update_juegos_listbox()
                messagebox.showinfo("Éxito", "Juego eliminado correctamente.")
        except IndexError:
            messagebox.showerror("Error", "Por favor, selecciona el juego que deseas eliminar.")
 
    def show_juego_details(self, event):
        """Muestra la dificultad, el personaje y la plataforma del juego seleccionado en una ventana emergente."""
        try:
            seleccion_index = self.juegos_listbox.curselection()[0]
            titulo = self.juegos_listbox.get(seleccion_index)
            dificultad, personaje, plataforma = self.juegos.get(titulo)
            detalles = f"Dificultad: {dificultad}\nPersonaje: {personaje}\nPlataforma: {plataforma}"
            messagebox.showinfo(f"Detalles de {titulo}", detalles)
        except IndexError:
            pass
 
    def change_bg_color(self):
        """Alterna el color de fondo de la ventana principal y sus widgets."""
        current_color = self.colors[self.color_index]
        self.config(bg=current_color)
       
        for widget in self.winfo_children():
            if isinstance(widget, tk.Frame) or isinstance(widget, tk.LabelFrame):
                widget.config(bg=current_color)
                for child in widget.winfo_children():
                    if isinstance(child, tk.Label):
                        child.config(bg=current_color)
       
        self.color_index = (self.color_index + 1) % len(self.colors)
 
    # Funciones para los menús de ayuda
    def mostrar_tutorial(self):
        """Muestra un tutorial sobre cómo usar la aplicación."""
        tutorial_text = (
            "1. Para añadir un juego, rellena los campos de texto y haz clic en 'Añadir Juego'.\n"
            "2. Para ver los detalles de un juego, haz clic en su título en la lista.\n"
            "3. Para eliminar un juego, selecciónalo en la lista y haz clic en 'Eliminar Juego'."
        )
        messagebox.showinfo("Tutorial de la aplicación", tutorial_text)
 
    def mostrar_funcionalidad1(self):
        """Explica la primera funcionalidad de la aplicación."""
        messagebox.showinfo("Funcionalidad 1", "Esta funcionalidad te permite guardar tus juegos, registrando su dificultad, el personaje que usaste y la plataforma para tener un seguimiento.")
 
    def mostrar_funcionalidad2(self):
        """Explica la segunda funcionalidad de la aplicación."""
        messagebox.showinfo("Funcionalidad 2", "Esta funcionalidad te permite visualizar un listado de todos los juegos guardados, con la opción de eliminarlos cuando ya no los necesites.")
 
    def mostrar_info(self):
        """Muestra una ventana de información de la aplicación."""
        messagebox.showinfo("Acerca de", "Biblioteca de Juegos v1.0\nCreado por sofia lopez holguin\nPermite guardar y eliminar tus juegos favoritos que ya jugaste para tener un seguimiento.")
 
if __name__ == "__main__":
    app = BibliotecaJuegos()
    app.mainloop()