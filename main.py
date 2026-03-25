import customtkinter as ctk
from tkinter import filedialog, messagebox
import os
import sys # <--- Necesario
from PIL import Image
from Funciones import proceso
import ctypes

# --- FUNCIÓN MÁGICA PARA RUTAS EN .EXE ---
def resource_path(relative_path):
    """ Obtiene la ruta absoluta de los recursos, compatible con PyInstaller """
    try:
        # PyInstaller crea una carpeta temporal y guarda la ruta en _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

class AppNuloMovimiento(ctk.CTk):
    def __init__(self):
        super().__init__()

        # --- 1. CONFIGURACIÓN ---
        self.title("Nulo Movimiento - Liverpool")
        self.geometry("500x400")
        self.resizable(False, False)
        
        # ICONO ---
        try:
            # USAMOS resource_path AQUÍ
            ruta_icono = resource_path(os.path.join('assets', 'logo_app.ico'))
            self.iconbitmap(ruta_icono)
            
            myappid = 'liverpool.nulo.movimiento.zacatecas' 
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
        except Exception as e:
            print(f"No se pudo cargar el icono: {e}")
        
        self.ruta_nulo = ""
        self.ruta_ventas = ""

        # --- 2. FONDO ---
        self.crear_fondo()

        # --- 3. BOTONES ---
        self.crear_botones_directos()

    def crear_fondo(self):
        # USAMOS resource_path AQUÍ TAMBIÉN
        ruta_fondo = resource_path(os.path.join('assets', 'fondo.jpeg'))
        try:
            img_pil = Image.open(ruta_fondo)
            self.img_fondo = ctk.CTkImage(light_image=img_pil, dark_image=img_pil, size=(500, 400))
            self.label_fondo = ctk.CTkLabel(self, image=self.img_fondo, text="")
            self.label_fondo.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print(f"Error imagen fondo: {e}")

    def crear_botones_directos(self):
        self.btn_nulo = ctk.CTkButton(self, text="Cargar archivo de Nulo Movimiento", command=self.click_nulo, 
                                     fg_color="#da0581", hover_color="#b00469", width=280, height=32)
        self.btn_nulo.place(relx=0.5, rely=0.25, anchor="center")

        self.btn_ventas = ctk.CTkButton(self, text="Cargar archivo de ventas", command=self.click_ventas, 
                                       fg_color="#da0581", hover_color="#b00469", width=280, height=32)
        self.btn_ventas.place(relx=0.5, rely=0.42, anchor="center")

        self.btn_generar = ctk.CTkButton(self, text="Generar Reporte", command=self.click_generar, 
                                        fg_color="gray", state="disabled", width=320, height=45, 
                                        font=("Roboto", 14, "bold"))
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
        self.ruta_destino = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("Archivo CSV", "*.csv")],
            initialfile="Top5_Resultados_NuloMovimiento.csv",
            title="¿Dónde quieres guardar el reporte final?"
        )

        if self.ruta_destino:
            try:
                proceso(self.ruta_nulo, self.ruta_ventas, self.ruta_destino)
                messagebox.showinfo("Éxito", f"Reporte generado correctamente en:\n{self.ruta_destino}")
                self.ruta_nulo = ""
                self.ruta_ventas = ""
                self.btn_nulo.configure(text="Cargar archivo de Nulo Movimiento", fg_color="#da0581")
                self.btn_ventas.configure(text="Cargar archivo de ventas", fg_color="#da0581")
                self.revisar_activacion()
            except Exception as e:
                messagebox.showerror("Error de Procesamiento", f"No se pudo generar el reporte.\nError: {str(e)}")

if __name__ == "__main__":
    app = AppNuloMovimiento()
    app.mainloop()