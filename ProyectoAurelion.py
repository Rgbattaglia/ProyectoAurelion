# -*- coding: utf-8 -*-
# Programa: Visor de Documentacion - Proyecto Aurelion
# Autor: Román Battaglia
# Versión: 1.2
# Fecha: Octubre 2025

# ======================================
# FUNCION PARA IMPRIMIR SECCIONES
# ======================================

def imprimir_seccion(op):
    if op == 1:
        print("""
              
=====================================
DESCRIPCIÓN GENERAL
=====================================

TEMA:
Análisis de ventas y comportamiento de clientes en una tienda minorista.

PROBLEMA:
Las tiendas tienen la información en distintas planillas (clientes, productos, ventas y detalles) 
y no pueden analizar fácilmente el rendimiento ni el comportamiento de los clientes.

SOLUCIÓN:
Desarrollar un programa que unifique esas tablas y permita consultar la documentación
de cada una para facilitar futuros análisis y automatizaciones.
""")
        
    elif op == 3:
        print("""
=====================================
PSEUDOCÓDIGO DEL PROGRAMA
=====================================

Inicio
    Crear variables con textos
    Mostrar opciones al usuario
        1. Descripciones de Tema, Fuente, Problema y Solución
        2. Ver tablas de referencia
            1. Clientes
            2. Productos
            3. Ventas
            4. Detalle
            5. Volver
        3. Ver estructura tablas (columnas, tipo, escala)
        4. Ver información del programa
        5. Sugerencias y mejoras de Copilot
        6. Salir
    Leer opción
    Si opción == 1..6 imprimir texto asociado 
    Si opción == 7 romper ciclo 
Fin 
""")
        
    elif op == 4:
        print("""
=====================================
DIAGRAMA DE FLUJO (Representación textual)
=====================================

[Inicio]
   ↓
[Crear variables con textos]
   ↓
[Mostrar menú principal]
   ↓
¿Opción seleccionada?
   ↓
 ┌──────────────────────────────────────────────────────────┐
 │ (1) Descripción general (Tema, Fuente, Problema, Solución)│
 │ (2) Submenú - Tablas: Clientes, Productos, Ventas, Detalle│
 │ (3) Ver estructura de tablas                              │
 │ (4) Ver información del programa                          │
 │ (5) Sugerencias y mejoras con Copilot                     │
 │ (6) Salir / Fin                                           │
 └──────────────────────────────────────────────────────────┘
   ↓
[Fin del programa]
""")

    elif op == 5:
        print("""
=====================================
SUGERENCIAS Y MEJORAS
=====================================

- Incluir carga automática de archivos Excel.
- Mostrar estadísticas simples de ventas.
- Exportar informes a PDF o CSV.
- Agregar gráficos de ventas por categoría.
- Incorporar funciones de análisis predictivo.
""")


# ======================================
# VARIABLES DE TEXTO
# ======================================

descripcion_general = """
INFORMACION GENERAL:
TEMA:
Análisis de ventas y comportamiento de clientes en una tienda minorista.

PROBLEMA:
Las tiendas tienen la información en distintas planillas (clientes, productos, ventas y detalles) 
y no pueden analizar fácilmente el rendimiento ni el comportamiento de los clientes.

SOLUCION:
Desarrollar un programa que unifique esas tablas y permita consultar la documentación
de cada una para facilitar futuros análisis y automatizaciones.
"""

estructura = """
Estructura de las tablas:
- CLIENTES: id_cliente, nombre_cliente, email, ciudad, fecha_alta
- PRODUCTOS: id_producto, nombre_producto, categoria, precio_unitario
- VENTAS: id_venta, fecha, id_cliente, medio_pago
- DETALLE_VENTAS: id_venta, id_producto, cantidad, precio_unitario, importe
"""

informacion_programa = """
INFORMACION DEL PROGRAMA:
Este programa fue desarrollado en Python como parte del proyecto Aurelion.
Su función es servir como visor de documentación de las tablas del sistema de ventas.
"""

clientes = """
Tabla: CLIENTES
| id_cliente | nombre_cliente | email | ciudad | fecha_alta |
"""

productos = """
Tabla: PRODUCTOS
| id_producto | nombre_producto | categoria | precio_unitario |
"""

ventas = """
Tabla: VENTAS
| id_venta | fecha | id_cliente | medio_pago |
"""

detalleVentas = """
Tabla: DETALLE_VENTAS
| id_venta | id_producto | cantidad | precio_unitario | importe |
"""

todas = clientes + productos + ventas + detalleVentas


# ======================================
# FUNCIONES DE MENÚ
# ======================================

import pandas as pd
import numpy as np

# Rutas de los archivos Excel
clientes_url = r"C:\Users\rbatt\OneDrive\Escritorio\RomanBattaglia-ProyectoAurelion\Base de Datos\clientes.xlsx"
productos_url = r"C:\Users\rbatt\OneDrive\Escritorio\RomanBattaglia-ProyectoAurelion\Base de Datos\productos.xlsx"
ventas_url = r"C:\Users\rbatt\OneDrive\Escritorio\RomanBattaglia-ProyectoAurelion\Base de Datos\ventas.xlsx"
detalles_url = r"C:\Users\rbatt\OneDrive\Escritorio\RomanBattaglia-ProyectoAurelion\Base de Datos\detalle_ventas.xlsx"

# Función para cargar archivos Excel
def cargar(url):
    try:
        df = pd.read_excel(url)
        df.columns = [str(c).strip().lower().replace(" ", "_") for c in df.columns]
        return df
    except Exception as e:
        print(f"[WARN] No se pudo leer el archivo {url} -> {e}")
        return None

# Cargar todos los datos
clientes = cargar(clientes_url)
productos = cargar(productos_url)
ventas = cargar(ventas_url)
detalle_ventas = cargar(detalles_url)

# Asegurar que la columna 'fecha' sea tipo datetime
#if ventas is not None and "fecha" in ventas.columns:
    #ventas["fecha"] = pd.to_datetime(ventas["fecha"], errors="coerce")
    
def mostrar_tablas():
    """Submenú para mostrar las tablas de referencia"""
    while True:
        print("\n=== TABLAS DE REFERENCIA ===")
        print("1. Clientes")
        print("2. Productos")
        print("3. Ventas")
        print("4. Detalle de ventas")
        print("5. Todas")
        print("6. Volver al menú principal")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            print(clientes)
        elif opcion == "2":
            print(productos)
        elif opcion == "3":
            print(ventas)
        elif opcion == "4":
            print(detalleVentas)
        elif opcion == "5":
            print(todas)
        elif opcion == "6":
            break
        else:
            print("Opción inválida. Intente nuevamente.")
        input("\nPresione Enter para continuar...")
# Ventas entre fechas
#def ventas_entre_fechas():
'''if ventas is None or "fecha" not in ventas.columns:
        print("[INFO] No hay datos de ventas con columna 'fecha'.")
        return
    inicio = input("Fecha inicio (YYYY-MM-DD): ").strip()
    fin = input("Fecha fin    (YYYY-MM-DD): ").strip()
    try:
        s = pd.to_datetime(inicio)
        f = pd.to_datetime(fin)
    except:
        print("[ERROR] Formato de fecha inválido. Usá YYYY-MM-DD.")
        return
    res = ventas[(ventas["fecha"] >= s) & (ventas["fecha"] <= f)]
    print(f"[OK] {len(res)} ventas entre {s.date()} y {f.date()}.")
    if len(res) > 0:
        print(res.head(20).to_string(index=False))

# Buscar ventas por cliente (id o texto en nombre)
def buscar_ventas_por_cliente():
    if ventas is None:
        print("[INFO] Tabla 'ventas' no disponible.")
        return
    q = input("Ingresá id_cliente o parte del nombre del cliente: ").strip()
    # si es número, buscar por id (col id_cliente)
    if q.isdigit() and "id_cliente" in ventas.columns:
        cid = int(q)
        res = ventas[ventas["id_cliente"] == cid]
    else:
        # intentar buscar por nombre en tabla clientes (si existe), obtener ids
        if clientes is None or "nombre_cliente" not in clientes.columns or "id_cliente" not in clientes.columns:
            print("[INFO] Tabla 'clientes' no tiene columnas esperadas (nombre_cliente / id_cliente).")
            return
        mask = clientes["nombre_cliente"].str.contains(q, case=False, na=False)
        ids = clientes.loc[mask, "id_cliente"].unique().tolist()
        if not ids:
            print(f"[INFO] No se encontraron clientes con '{q}'.")
            return
        res = ventas[ventas["id_cliente"].isin(ids)]
    print(f"[OK] {len(res)} ventas encontradas para '{q}'.")
    if len(res) > 0:
        print(res.head(20).to_string(index=False))'''

def menu_principal():
    """Menú principal del programa"""
    while True:
        print("\n=== MENU PRINCIPAL ===")
        print("1. Descripción general (Tema, Fuente, Problema, Solución)")
        print("2. Ver tablas de referencia")
        print("3. Ver estructura / pseudocódigo")
        print("4. Ver diagrama de flujo")
        print("5. Sugerencias y mejoras con Copilot")
        print("6. Salir")

        opcion = input("Ingrese una opción: ").strip()

        if opcion == "1":
            imprimir_seccion(1)
            input("\nPresione Enter para volver al menú principal...")
        elif opcion == "2":
            mostrar_tablas()
        elif opcion == "3":
            imprimir_seccion(3)
            input("\nPresione Enter para volver al menú principal...")
        elif opcion == "4":
            imprimir_seccion(4)
            input("\nPresione Enter para volver al menú principal...")
        elif opcion == "5":
            imprimir_seccion(5)
            input("\nPresione Enter para volver al menú principal...")
        elif opcion == "6":
            print("\nGracias por usar el programa. ¡Hasta luego!\n")
            break
        else:
            print("Opción inválida. Por favor ingrese un número del 1 al 6.")


# ======================================
# EJECUCIÓN PRINCIPAL
# ======================================

if __name__ == "__main__":
    try:
        menu_principal()
    except KeyboardInterrupt:
        print("\n\nPrograma interrumpido por el usuario. Cerrando...\n")
