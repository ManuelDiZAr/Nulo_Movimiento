import pandas as pd
from tkinter import messagebox
import sys

def limpieza_nulos(ruta_nulo):
    # print("Nuevo intento-----------")
    # ruta="/home/usuario/Documentos/Mia/NULO MOV-crudo.xls"
    ruta_destino="/home/usuario/Documentos/Mia/NULO MOVIMIENTO - LIMPIO.csv"
    df_crudo=pd.read_csv(ruta_nulo)
    #print(df_crudo.head(20))
    fila_inicio=None

    #Buscamos la fila donde comienze por 'Tienda y SKU'

    for i in range(len(df_crudo)):
        fila_texto=[str(s).upper()for s in df_crudo.iloc[i]]
        #Solo si encuentra ambas palabras en la misma fila
        if any("TIENDA" in s for s in fila_texto) and any("SKU" in s for s in fila_texto):
            fila_inicio=i+1 #Recorremos toda la tabla para encontrar la fila donde se encuentran los encabezados
            break
    if fila_inicio==0: #Si la tabla no tiene encabezados basura, asignamos la fila de inicio en 0
        fila_inicio=0
    print(f"La tabla comienza en: {fila_inicio}")

    df_nulo=pd.read_csv(ruta_nulo, skiprows=fila_inicio)
    print(df_nulo.columns.tolist())
    print(df_nulo)

    #Eliminamos las Filas que suman el total de SKUs y Tienda. 
    df_nulo=df_nulo[~df_nulo['SKU'].astype(str).str.contains('Resultado', na=False)]
    df_nulo=df_nulo[~df_nulo['Tienda'].astype(str).str.contains('Resultado', na=False)]
    #df_nulo=df_nulo.fillna(0) 
    print("TERMINE DE LIMPIAR EL NULO")
    #df_nulo.to_csv(ruta_destino, index=False, encoding='utf-8-sig')
    return df_nulo

def limpieza_ventas(ruta_ventas):
    # print("Nuevo intento-----------")
    # ruta="/home/usuario/Documentos/Mia/NULO MOV-crudo.xls"
    ruta_destino="/home/usuario/Documentos/Mia/VENTAS - LIMPIO.csv"
    df_crudo=pd.read_csv(ruta_ventas)
    #print(df_crudo.head(20))
    fila_inicio=None

    #Buscamos la fila donde comienze por 'Articulo Generico'

    for i in range(len(df_crudo)):
        fila_texto=[str(s).upper()for s in df_crudo.iloc[i]]
        #Solo si encuentra ambas palabras en la misma fila
        if any("SKU" in s for s in fila_texto) and any("TIENDA" in s for s in fila_texto):
            fila_inicio=i+1
            break
    if fila_inicio==None:
        fila_inicio=0
   
    print(f"La tabla comienza en: {fila_inicio}")
    df_ventas=pd.read_csv(ruta_ventas, skiprows=fila_inicio)
    print(df_ventas.columns.tolist())
    print(df_ventas)

    #Elimino las filas de Resultado
    df_ventas=df_ventas[~df_ventas['SKU'].astype(str).str.contains('Resultado', na=False)]
    df_ventas=df_ventas[~df_ventas['Tienda'].astype(str).str.contains('Resultado', na=False)]
    #df_ventas=df_ventas.fillna(0)
    print(df_ventas)
    print("TERMINE DE LIMPIAR VENTAS")
    #df_ventas.to_csv(ruta_destino, index=False, encoding='utf-8-sig')
    return df_ventas

def proceso(ruta_nulo,ruta_ventas, ruta_destino):
    
    df_nulo=limpieza_nulos(ruta_nulo)
    df_ventas=limpieza_ventas(ruta_ventas)

    print(f"SKUs en Nulo: {df_nulo['SKU'].nunique()}")
    print(f"SKUs en Ventas: {df_ventas['SKU'].nunique()}")

    #Convierto a String el contenido de ambas columnas SKU, para no tener problemas de coincidencias. 
    df_nulo['SKU'] = df_nulo['SKU'].astype(str).str.strip()
    df_ventas['SKU'] = df_ventas['SKU'].astype(str).str.strip()
    coincidencias = df_nulo['SKU'].isin(df_ventas['SKU']).sum()
    if coincidencias == 0:
         print("No se encontraron coincidenciasde SKUs")
         messagebox.showerror("Error de Datos",
         "Ninguno de los SKUs del archivo de Nulo Movimiento aparece en el archivo de Ventas.\n"
         "¿Seguro que descargaste el reporte correcto?")
        
         sys.exit()
        

    
    df_cruce=pd.merge(df_nulo,df_ventas, on='SKU', how='left') #Uno ambas tablas con un leftJOIN. Esto para conseguir una sola tablam en funcion
    #De los SKUS que no vendo
   
    #df_cruce.to_csv("Tabla Cruce.csv", index=False, encoding='utf-8-sig') #Exporto la tabla union para validar el flujo
    #df_cruce['Ventas'] = df_cruce['Ventas'].fillna(0) #Lleno con ceros los espacios en blanco que se hayan generado durante la union
    print("CSV Cruce generado")


    df_ordenado=df_cruce.sort_values( #Ordeno por SKU ascendente, luego por OH ascendente y por ventas descendente.
    by=['SKU','OH_y','Ventas'],
    ascending=[True,True,False]
    )

    #df_ordenado.to_csv("Tabla Ordenado.csv", index=False, encoding='utf-8-sig')#Genero CSV para validar el flujo
    print("CSV Ordenado generado")

    df_resultado=df_ordenado.groupby('SKU').head(5) #Extraigo solo las 3 primeras tiendas de cada SKU
    #Redifino los nuevos nombres
    nuevos_Nombres={
         'Descripcion_x': 'Descripcion Articulo',
         'OH_x':'Mi OH',
         'Tienda_y':'Tienda Candidato',
         'OH_y':'OH de Tienda Candidato',
     }
    
    columas_utiles=['SKU','Descripcion Articulo', '# Tienda', 'Tienda Candidato','Ventas',
                    'OH de Tienda Candidato','Mi OH'] 

    df_resultado=df_resultado.rename(columns=nuevos_Nombres)
    df_resultado=df_resultado[columas_utiles]
    df_resultado=df_resultado.dropna(axis=1, how='all')
    df_resultado.to_csv(ruta_destino, index=False, encoding='utf-8-sig')