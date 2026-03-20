import pandas as pd
from tkinter import messagebox
import sys

def formato(ruta_archivo,salto):
    print("-------NUEVO INTENTO-----------")
    if ".csv" in ruta_archivo.lower():
        df_crudo=pd.read_csv(ruta_archivo,skiprows=salto,encoding='utf-8',)
        df_crudo.columns = df_crudo.columns.str.strip()
        print("Es un CSV")
    elif ".xlsx" in ruta_archivo.lower():
        df_crudo=pd.read_excel(ruta_archivo,skiprows=salto,engine="openpyxl", dtype=str)
        df_crudo.columns = df_crudo.columns.str.strip()
        print("Es un Excel xlsx")
    elif ".xls" in ruta_archivo.lower():
        df_crudo=pd.read_excel(ruta_archivo,skiprows=salto,engine="xlrd", dtype=str)
        df_crudo.columns = df_crudo.columns.str.strip()
        print("Es un Excel xls")
    else: 
        messagebox.showerror("Error de Formato","Alguno de tus archivos no están en CSV o EXCEL")
        sys.exit() #Si se cumple la condición, el programa se cierra.
    return df_crudo


def limpieza_archivo(ruta_archivo): #Esta funcion limpia los CSV del usuario.
    # print("Nuevo intento-----------")
    
    df_crudo=formato(ruta_archivo,0)
    
    
    fila_inicio=None

    #Buscamos la fila donde comienze por 'Tienda y SKU'

    for i in range(len(df_crudo)): #Recorremos todas las filas del archivo, para buscar TIENDA Y SKU
        fila_texto=[str(s).upper()for s in df_crudo.iloc[i]] #Pasamos a mayusculas cada linea, para evitar errores.
        #Solo si encuentra ambas palabras en la misma fila
        if any("TIENDA" in s for s in fila_texto) and any("SKU" in s for s in fila_texto):
            fila_inicio=i+1 #Recorremos toda la tabla para encontrar la fila donde se encuentran los encabezados, y asignamos la fila inicio
            break
    if fila_inicio==0: #Si la tabla no tiene encabezados basura, asignamos la fila de inicio en 0
        fila_inicio=0
    print(f"La tabla comienza en: {fila_inicio}")
    
    #Volvemos a generar el DF
    df_archivo=formato(ruta_archivo,fila_inicio)
    #df_archivo=pd.read_csv(ruta_archivo, skiprows=fila_inicio) 
    print(df_archivo.columns.tolist())
    print(df_archivo)

    #Eliminamos las Filas que suman el total de SKUs y Tienda. 
    df_archivo=df_archivo[~df_archivo['SKU'].astype(str).str.contains('Resultado', na=False)]
    df_archivo=df_archivo[~df_archivo['Tienda'].astype(str).str.contains('Resultado', na=False)]
    #df_archivo=df_archivo.fillna(0) 
    print("TERMINE DE LIMPIAR EL DF_Archivo")
    
    return df_archivo #Regresamos el DF al resultado de la función

def proceso(ruta_nulo,ruta_ventas, ruta_destino): #Esta funcion hace el merge de 2 DataFrames y exporta el DF final.
    
    df_nulo=limpieza_archivo(ruta_nulo) #Creamos el DF de nulo movimiento
    df_ventas=limpieza_archivo(ruta_ventas) #Creamos el DF de ventas

    print(f"SKUs en Nulo: {df_nulo['SKU'].nunique()}")
    print(f"SKUs en Ventas: {df_ventas['SKU'].nunique()}")

    #Convierto a String el contenido de ambas columnas SKU, para no tener problemas de coincidencias entre numeros y cadenas. 
    df_nulo['SKU'] = df_nulo['SKU'].astype(str).str.strip()
    df_ventas['SKU'] = df_ventas['SKU'].astype(str).str.strip()
    coincidencias = df_nulo['SKU'].isin(df_ventas['SKU']).sum() #Verificamos si hay almenos un SKU de Nulo en Ventas, antes de procesar nada. 
    if coincidencias == 0: #Si no hay almenos un SKU, se lanza este error al usuario
         print("No se encontraron coincidenciasde SKUs")
         messagebox.showerror("Error de Datos",
         "Ninguno de los SKUs del archivo de Nulo Movimiento aparece en el archivo de Ventas.\n"
         "¿Seguro que descargaste el reporte correcto?")
        
         sys.exit() #Si se cumple la condición, el programa se cierra.
        

    df_cruce=pd.merge(df_nulo,df_ventas, on='SKU', how='left') #Uno ambas tablas con un leftJOIN. Esto para conseguir una sola tabla en funcion
    #De los SKUS que no vendo
   
    df_ordenado=df_cruce.sort_values( #Ordeno por SKU ascendente, luego por OH ascendente y por ventas descendente.
    by=['SKU','OH_y','Ventas'],
    ascending=[True,True,False]
    )

    df_resultado=df_ordenado.groupby('SKU').head(5) #Extraigo solo las 3 primeras tiendas de cada SKU
    #Redifino los nuevos nombres de la tabla final
    nuevos_Nombres={
         'Descripcion_x': 'Descripcion Articulo',
         'OH_x':'Mi OH',
         'Tienda_y':'Tienda Candidato',
         'OH_y':'OH de Tienda Candidato',
     }
    #Creo una lista para utilizar como filtro en la tabla final
    columas_utiles=['SKU','Descripcion Articulo', '# Tienda', 'Tienda Candidato','Ventas',
                    'OH de Tienda Candidato','Mi OH'] 

    df_resultado=df_resultado.rename(columns=nuevos_Nombres) #Asigno los nuevos nombres al DF Final
    df_resultado=df_resultado[columas_utiles] #Filtro las columnas importantes
    df_resultado=df_resultado.dropna(axis=1, how='all') #Elimino las columnas vacias
    df_resultado.to_csv(ruta_destino, index=False, encoding='utf-8-sig') #Exporto al data frame final a CSV
    print("Reporte Final Generado Con Éxito")