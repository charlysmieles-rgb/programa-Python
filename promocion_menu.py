# ---------------------------------------------------------------
# CONSTANTES DE LA PROMOCIÓN
# ---------------------------------------------------------------
CATEGORIA_OBJETIVO = "Platos fuertes"   # categoría que entra en promoción
UMBRAL_PRECIO = 20000                   # el precio base debe ser MAYOR a este valor
PORCENTAJE_DESCUENTO = 0.15             # 15 %

# ---------------------------------------------------------------
# MATRIZ DEL MENÚ: [Nombre del producto, Categoría, Precio base]
# ---------------------------------------------------------------
menu = [
    ["Bandeja paisa",       "Platos fuertes", 32000],
    ["Sancocho de gallina", "Platos fuertes", 28000],
    ["Pechuga a la plancha", "Platos fuertes", 18000],
    ["Ensalada César",      "Entradas",       15000],
    ["Limonada de coco",    "Bebidas",         9000],
    ["Tres leches",         "Postres",        12000],
    ["Churrasco",           "Platos fuertes", 45000],
]


# ---------------------------------------------------------------
# MÓDULO (FUNCIÓN): calcula el precio final de un producto
# ---------------------------------------------------------------
def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    """
    Retorna el precio final de un producto.

    Parámetros:
        categoria          -- categoría del producto (texto)
        precio_base        -- precio sin descuento (número)
        categoria_objetivo -- categoría que entra en la promoción (texto)
        umbral             -- el precio base debe ser mayor a este valor (número)
    """
    if categoria == categoria_objetivo and precio_base > umbral:
        return precio_base - (precio_base * PORCENTAJE_DESCUENTO)
    return precio_base


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------
print("=" * 70)
print("PROMOCIÓN DEL RESTAURANTE")
print(f"Categoría objetivo: {CATEGORIA_OBJETIVO}")
print(f"Umbral de precio base: mayor a ${UMBRAL_PRECIO:,}")
print(f"Descuento: {int(PORCENTAJE_DESCUENTO * 100)} %")
print("=" * 70)
print(f"{'Producto':<24}{'Precio base':>14}{'Precio final':>16}  Promoción")
print("-" * 70)

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(
        categoria, precio_base, CATEGORIA_OBJETIVO, UMBRAL_PRECIO
    )

    if precio_final < precio_base:
        estado = "Aplicada"
    else:
        estado = "No aplica"

    print(f"{nombre:<24}{'$' + format(precio_base, ',.0f'):>14}{'$' + format(precio_final, ',.0f'):>16}  {estado}")

print("=" * 70)