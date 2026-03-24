import customtkinter as ctk
from tkinter import filedialog, messagebox
import os
from PIL import Image
from Funciones import proceso
import ctypes

class AppNuloMovimiento(ctk.CTk):
    def __init__(self):
        super().__init__()

        # --- 1. CONFIGURACIÓN ---
        self.title("Nulo Movimiento - Liverpool")
        self.geometry("500x400")
        self.resizable(False, False)
        
        #ICONO ---
        try:
            # Construimos la ruta hacia assets/logo_app.ico
            ruta_icono = os.path.join('assets', 'logo_app.ico')
            
            # 1. Esto pone el icono en la ventana (esquina superior izquierda)
            self.iconbitmap(ruta_icono)
            
            # 2. Esto "fuerza" a Windows a mostrarlo en la barra de tareas
            # Sin esto, Windows muestra el icono de Python por defecto
            myappid = 'liverpool.nulo.movimiento.zacatecas' 
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
        except Exception as e:
            print(f"No se pudo cargar el icono: {e}")
        
        # Atributos de rutas
        self.ruta_nulo = ""
        self.ruta_ventas = ""

        # --- 2. FONDO (CAPA 0) ---
        self.crear_fondo()

        # --- 3. BOTONES (CAPA 1) ---
        self.crear_botones_directos()

    def crear_fondo(self):
        ruta_fondo = os.path.join('assets', 'fondo.jpeg')
        try:
            img_pil = Image.open(ruta_fondo)
            self.img_fondo = ctk.CTkImage(light_image=img_pil, dark_image=img_pil, size=(500, 400))
            self.label_fondo = ctk.CTkLabel(self, image=self.img_fondo, text="")
            self.label_fondo.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print(f"Error imagen: {e}")

    def crear_botones_directos(self):
        # BOTÓN 1: 
        self.btn_nulo = ctk.CTkButton(
            self, 
            text="Cargar archivo de Nulo Movimiento",
            command=self.click_nulo, 
            fg_color="#da0581", 
            hover_color="#b00469",
            width=280,
            height=32
        )
        self.btn_nulo.place(relx=0.5, rely=0.25, anchor="center")

        # BOTÓN 2: 
        self.btn_ventas = ctk.CTkButton(
            self, 
            text="Cargar archivo de ventas",
            command=self.click_ventas, 
            fg_color="#da0581", 
            hover_color="#b00469",
            width=280,
            height=32
        )
        self.btn_ventas.place(relx=0.5, rely=0.42, anchor="center")

        # BOTÓN GENERAR: 
        self.btn_generar = ctk.CTkButton(
            self, 
            text="Generar Reporte",
            command=self.click_generar, 
            fg_color="gray", 
            state="disabled",
            width=320,    # Más ancho que los anteriores
            height=45,     # Más grueso/alto
            font=("Roboto", 14, "bold") # Texto más imponente
        )
        self.btn_generar.place(relx=0.5, rely=0.65, anchor="center")

    def click_nulo(self):
        path = filedialog.askopenfilename()
        if path:
            self.ruta_nulo = path
            self.btn_nulo.configure(text="✅ Nulo Cargado", fg_color="#2ecc71")
            self.revisar_activacion()

    def click_ventas(self):
        path = filedialog.askopenfilename()
        if path:
            self.ruta_ventas = path
            self.btn_ventas.configure(text="✅ Ventas Cargadas", fg_color="#2ecc71")
            self.revisar_activacion()

    def revisar_activacion(self):
        if self.ruta_nulo and self.ruta_ventas:
            self.btn_generar.configure(state="normal", fg_color="#da0581")

    
    def click_generar(self):
        """Pide la ruta de guardado y ejecuta la lógica de procesamiento"""
        # 1. Abrimos la ventana de "Guardar como"
        self.ruta_destino = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("Archivo CSV", "*.csv")],
            initialfile="Top5_Resultados_NuloMovimiento.csv",
            title="¿Dónde quieres guardar el reporte final?"
        )

        # 2. Si el usuario no canceló la ventana de guardado
        if self.ruta_destino:
            try:
                # 3. Llamamos a la función proceso() que importaste de Funciones.py
                # Le pasamos las rutas que guardamos en self.ruta_nulo y self.ruta_ventas
                proceso(self.ruta_nulo, self.ruta_ventas, self.ruta_destino)
                
                # 4. Mensaje de éxito
                messagebox.showinfo("Éxito", f"Reporte generado correctamente en:\n{self.ruta_destino}")
                
                # 5. Opcional: Limpiamos los botones para un nuevo proceso
                self.ruta_nulo = ""
                self.ruta_ventas = ""
                self.btn_nulo.configure(text="Cargar archivo de Nulo Movimiento", fg_color="#da0581")
                self.btn_ventas.configure(text="Cargar archivo de ventas", fg_color="#da0581")
                self.revisar_activacion() # Esto volverá a desactivar el botón de generar

            except Exception as e:
                # Si algo sale mal en la función proceso (error de pandas, archivo abierto, etc.)
                messagebox.showerror("Error de Procesamiento", f"No se pudo generar el reporte.\nError: {str(e)}")
if __name__ == "__main__":
    app = AppNuloMovimiento()
    app.mainloop()