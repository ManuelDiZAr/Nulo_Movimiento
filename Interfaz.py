import customtkinter as ctk
from tkinter import filedialog, messagebox
import sys
import os
import ctypes

from Funciones import proceso

ruta_nulo=""
ruta_ventas=""
ruta_destino=""

def mostrar_disclaimer(): #Esta funcion genera la ventana que salta al abrir el programa
    # Crear la ventana emergente
    ventana_aviso = ctk.CTkToplevel(app)
    ventana_aviso.title("Aviso Importante")
    ventana_aviso.geometry("350x200")
    ventana_aviso.resizable(False, False)
    
    # Hacer que la ventana aparezca siempre encima de la principal
    ventana_aviso.attributes("-topmost", True)
    # Centrar la ventana (opcional)
    ventana_aviso.grab_set() 

    # Texto del Disclaimer
    label = ctk.CTkLabel(
        ventana_aviso, 
        text=disclaimer_text, 
        wraplength=300, 
        font=("Roboto", 12),
        justify="center"
    )
    label.pack(pady=20, padx=20)

    # Botón para cerrar
    btn_aceptar = ctk.CTkButton(
        ventana_aviso, 
        text="He leído y acepto", 
        command=ventana_aviso.destroy
    )
    btn_aceptar.pack(pady=10)

# Llamar a la función justo después del geometry
app = ctk.CTk()
app.title("Nulo Movimiento")
app.geometry("300x250")

def recurso_path(relativa): # PyInstaller crea una carpeta temporal y guarda la ruta en _MEIPASS
    
    base_path = getattr(sys, '_MEIPASS', os.path.abspath("."))
    return os.path.join(base_path, relativa)

def click_nulo(): #Esta funcion guarda la ruta del archivo de nulo movimiento
    global ruta_nulo
    ruta_nulo=ctk.filedialog.askopenfilename()
    revisar_activacion()
    return ruta_nulo
    

def click_ventas(): #Esta funcion guarda la ruta del archivo de Ventas
    global ruta_ventas
    ruta_ventas=ctk.filedialog.askopenfilename()
    revisar_activacion()
    return ruta_ventas
    

def click_generar(): #Esta funcion guarda la ruta de exportación y llama a proceso()
    # Abrimos la ventana de "Guardar como"
    global ruta_nulo
    global ruta_ventas
    global ruta_destino
    ruta_destino = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("Archivo CSV", "*.csv")],
        initialfile="Top5_Resultados_NuloMovimiento.csv",
        title="¿Dónde quieres guardar el reporte final?"
    )

    if ruta_destino:  # Si el usuario no canceló la ventana
       
       proceso(ruta_nulo,ruta_ventas,ruta_destino)
    ruta_nulo=""
    ruta_ventas=""
    revisar_activacion()

def revisar_activacion(): #Esta funcion checa el status de ambas rutas, para activar o desactivar el botón de Generar Reporte
    # Si ambas variables tienen algo (no están vacías)
    if ruta_nulo and ruta_ventas:
        btn_generar.configure(state="normal", fg_color="#da0581")
    else:
        btn_generar.configure(state="disabled", fg_color="gray")


#Se implementa el logo de liverpool en la app
try:
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("identificador_unico")
except:
    pass 
app=ctk.CTk()
app.protocol("WM_DELETE_WINDOW", sys.exit)
app.title("Nulo Movimiento")
app.geometry("300x150")
app.resizable(False, False)
try:
    app.iconbitmap(recurso_path("logo_app.ico"))
except:
    pass


btn_nulo=ctk.CTkButton(app, text="Cargar archivo de Nulo Movimiento", #Se implementa el boton de cargar nulo movimiento
                          command=click_nulo, 
                          fg_color="#da0581", 
                          hover_color="#da0581")
btn_nulo.pack(pady=10) #Se genera el boton en la ventana

btn_ventas=ctk.CTkButton(app, text="Cargar archivo de ventas",command=click_ventas, #Se implementa el boton de cargar ventas
                          fg_color="#da0581", 
                          hover_color="#da0581")
btn_ventas.pack(pady=10) #Se genera el boton en la ventana

btn_generar = ctk.CTkButton( #Se implementa el boton de generar reporte
    app, 
    text="Generar Reporte",
    command=click_generar, 
    fg_color="gray",      # Color neutro mientras está apagado
    state="disabled",     # Desactivado por defecto
    hover_color="#da0581"
) 
btn_generar.pack(pady=10) #Se genera el boton en la ventana

disclaimer_text = ( #Se define el mensaje de disclaimer
    "Este reporte identifica y sugiere un Top 5 de tiendas para la rotación de "
    "inventario con nulo movimiento. Este software es una herramienta de consulta y "
    "no ejecuta ni gestiona movimientos físicos o lógicos en el sistema."
)

mostrar_disclaimer() #Se muestra el mensaje como primera acción
app.mainloop() #Se llama al loop de la app