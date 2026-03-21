# 📦 Nulo Movimiento: Analizador de Inventario Inteligente

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/UI-CustomTkinter-6A5ACD?style=for-the-badge&logo=python&logoColor=white)

## 🎯 Propósito
Herramienta de generación de reportes que optimiza la rotación de inventario mediante la identificación de productos estancados y su cruce con los puntos de venta de mayor demanda (TOP 5 de tiendas candidatas).

### 🎥 Demo del Programa
![Demostración de Nulo Movimiento](assets/demo.gif)

## 🚀 Características
* **Análisis Multiformato:** Carga y procesa archivos `.csv`, `.xlsx` y `.xls` de forma nativa.
* **Lógica de Cruce:** Vincula datos de stock sin movimiento con reportes regionales para sugerir reubicaciones estratégicas.
* **Interfaz de Usuario:** Experiencia limpia y moderna desarrollada con CustomTkinter.

## 📋 Estructura de Columnas Requerida
Para que el análisis sea correcto, los archivos deben contener las siguientes columnas exactas:

### 📗 Archivo Nulo Movimiento
| Columna | Descripción |
| :--- | :--- |
| **SKU** | Identificador único del producto. |
| **Tienda** | Nombre o número de la sucursal de origen. |
| **OH** | Stock actual en el almacén/tienda (On Hand). |

### 📗 Archivo Ventas
| Columna | Descripción |
| :--- | :--- |
| **SKU** | Identificador único del producto. |
| **Tienda** | Sucursal de destino potencial. |
| **Ventas** | Unidades vendidas en el periodo analizado. |
| **OH_Tienda** | Stock actual disponible en la tienda de destino. |

## 🧠 Desafíos Técnicos
* **Arquitectura Modular:** Separación estricta entre la lógica de procesamiento (`Funciones.py`) y la interfaz gráfica (`Interfaz.py`) para facilitar el mantenimiento.
* **Gestión de Motores de Datos:** Implementación de `openpyxl` y `xlrd` para asegurar compatibilidad con archivos Excel antiguos y modernos.
* **Validación de UI:** Control de estados en los botones para guiar al usuario en el flujo correcto de carga de datos.

## ⚙️ Instalación
1. Clona el repositorio.
2. Instala las dependencias:
   ```bash
   pip install pandas customtkinter openpyxl xlrd
3. Ejecuta el programa principal
    ```bash
   python Interfaz.py