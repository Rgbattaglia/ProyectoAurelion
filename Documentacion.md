# 1° Demo: asincrónica

## Tema, problema, solución
**Tema:** Análisis de ventas y comportamiento de clientes en una tienda minorista, integrando información de clientes, productos, ventas y detalle de ventas para obtener una visión integral del negocio. 
**Problema:** Las tiendas minoristas cuentan con múltiples planillas de datos (clientes, productos, ventas y detalle de ventas), pero no tiene una forma unificada de analizarlas y comprender el comportamiento de sus clientes, optimizar el inventario y detectar tendencias de ventas
Esta dispersión de información dificulta responder preguntas para análisis de datos:

• ¿Cuáles son las fechas o períodos de mayor venta? ¿Cuál es el producto más vendido en términos de unidades? → Sumando las cantidades en la tabla de detalle de ventas por producto.

• ¿Qué cliente ha realizado más compras en total? → Contando las ventas por cliente y ordenando por frecuencia.
	
• ¿Cuál fue el total de ingresos generados en un período específico? → Multiplicando cantidad × precio unitario y filtrando por fecha.

• ¿Qué productos generan más ingresos (no solo unidades vendidas)? → Analizando el monto total por producto.
	
• ¿Cuál es la distribución geográfica de los clientes más activos? → Si tenés campos como ciudad o provincia en la tabla de clientes.

• ¿Qué día o mes tiene mayor volumen de ventas? → Agrupando por fecha y sumando montos.
	
• ¿Qué clientes compran productos de mayor valor promedio? → Calculando el ticket promedio por cliente.
	
• ¿Hay productos que nunca se han vendido? Comparando la tabla de productos con los IDs en detalle de ventas.

• ¿Cuál es la tasa de repetición de compra por cliente? → Analizando si los clientes vuelven a comprar y con qué frecuencia.

• ¿Qué combinación de productos se vende con mayor frecuencia? → Explorando patrones de productos comprados juntos (análisis de cesta).
	
• ¿Cuál es la forma de pago más utilizada por los clientes? → Agrupando las ventas por tipo de pago y contando la frecuencia de cada una.

• ¿Qué forma de pago está asociada a los tickets más altos?
	
• ¿Hay diferencias en la forma de pago según el tipo de producto?

• ¿Qué clientes prefieren métodos digitales vs. tradicionales?

Además, la ausencia de un sistema interactivo impide consultar rápidamente la documentación o generar reportes automáticos, lo que limita la toma de decisiones basada en datos.

**Solución:** Desarrollar un sistema basado en bases de datos que consolide información de clientes, productos y transacciones, permitiendo generar reportes de rendimiento, productos más vendidos y comportamiento de compra.

## 2. Dataset de referencia
**Fuente:** Datos generados con fines educativos, provista por Guayerd & IBM.  

**Definición:** Conjunto de archivos que simulan la actividad comercial de la tienda Aurelion. Incluye clientes, productos, ventas y el detalle de cada operación.  

## Estructura, tipos y escalas de la base de datos

### Tabla: clientes
| Columna        | Tipo de dato     | Escala de medición           |
|----------------|-----------------|------------------------------|
| id_cliente     | int             | Nominal (identificador)      |
| nombre_cliente | string          | Nominal                      |
| email          | string          | Nominal                      |
| ciudad         | string          | Nominal                      |
| fecha_alta     | date            | Intervalo                    |

Filas: 100, Columnas: 5  

---

### Tabla: productos
| Columna          | Tipo de dato | Escala de medición           |
|------------------|-------------|------------------------------|
| id_producto      | int         | Nominal (identificador)      |
| nombre_producto  | string      | Nominal                      |
| categoria        | string      | Nominal                      |
| precio_unitario  | int         | Razón                        |

Filas: 100, Columnas: 4  

---

### Tabla: ventas
| Columna         | Tipo de dato     | Escala de medición           |
|-----------------|-----------------|------------------------------|
| id_venta        | int             | Nominal (identificador)      |
| fecha           | date.           | Intervalo                    |
| id_cliente      | int             | Nominal (FK)                 |
| nombre_cliente  | string          | Nominal                      |
| email           | string          | Nominal                      |
| medio_pago      | string          | Nominal                      |

Filas: 120, Columnas: 6  

---

### Tabla: detalle_ventas
| Columna         | Tipo de dato | Escala de medición           |
|-----------------|-------------|------------------------------|
| id_venta        | int         | Nominal (FK)                 |
| id_producto     | int.        | Nominal (FK)                 |
| nombre_producto | string      | Nominal                      |
| cantidad        | int         | Razón                        |
| precio_unitario | float       | Razón                        |
| importe         | float       | Razón                        |

Filas: 343, Columnas: 6

## Primary Key (PK) y Foreign Key (FK)

### Primary Key (PK)
| Tabla           | Primary Key                      |
|-----------------|---------------------------------|
| clientes        | id_cliente                      |
| productos       | id_producto                     |
| ventas          | id_venta                        |
| detalle_ventas  | id_venta + id_producto (compuesta) |

> Nota: En `detalle_ventas`, cada fila se identifica por la combinación de `id_venta` y `id_producto`. Si hubiera un `id_detalle` único, ese también podría ser la PK.

### Foreign Key (FK)
| Tabla           | Columna (FK)       | Apunta a              |
|-----------------|------------------|----------------------|
| ventas          | id_cliente        | clientes.id_cliente  |
| detalle_ventas  | id_venta          | ventas.id_venta      |
| detalle_ventas  | id_producto       | productos.id_producto |


## Diagrama Relacional (ER) de la base de datos

![Diagrama ER](C:\Users\ALE\Documents\RESPALDO\bak\2025\IBM AI\Entrega\Sprint 1\Alejandra Vera Vernhet - Proyecto Aurelion\Imagenes)

## Pseudocodigo programa para visualizar datos obtenidos
Inicio
    Creacion variables con textos
    Mostrar opciones al usuario
        1. Descripciones de Tema, Fuente, Problema y Solucion
        2. Ver tablas de referencia
            1. Clientes
            2. Productos
            3. Ventas
            4. Detalle
            5. Volver
        3. Ver estuctura tablas (columnas, tipo, escala)
        4. Ver informacion del programa
        5. Sugerencias y mejoras de Copilot
        6. Salir
 ## Diagrama de flujo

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
 
## Informacion para el usuario del programa
El presente programa permite visualizar la documentacion inherente a las ventas de la empresa Aurelion. 
Para poder acceder a la misma solo ingrese una opcion valida.

## Repositorio en gitHub
El presente proyecto se encuentra en un repositorio
https://github.com/Rgbattaglia/ProyectoAurelion
