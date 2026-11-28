# Autor: Jeisson Andres Rico Mosquera
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA - Problema 4

def contar_titulos_destacados(matriz_catalogo, umbral_calificacion, anio_limite):
    """
    Recorre la matriz del catálogo, muestra los títulos válidos y retorna
    la cantidad total que cumple con la calificación y el año límite.
    """
    contador = 0
    print("\nTítulos que cumplen con ambos criterios:")

    for pelicula in matriz_catalogo:
        titulo = pelicula[0]
        anio_lanzamiento = pelicula[1]
        calificacion = pelicula[2]

        if calificacion >= umbral_calificacion and anio_lanzamiento >= anio_limite:
            contador += 1
            print(f" - {titulo} (Año: {anio_lanzamiento} | Calificación: {calificacion})")

    return contador


# Matriz con 7 títulos: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
catalogo = [
    ["Dune: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
    ["Oppenheimer", 2023, 8.5, "Drama"],
    ["Interestelar", 2014, 9.0, "Ciencia Ficción"],
    ["Spider-Man: Across the Spider-Verse", 2023, 8.7, "Animación"],
    ["The Batman", 2022, 7.8, "Acción"],
    ["Inception", 2010, 8.8, "Ciencia Ficción"],
    ["Pobres Criaturas", 2023, 8.1, "Fantasía"]
]

# Solicitud de criterios de popularidad y actualidad por teclado
print("=== CONSULTA DE CATÁLOGO - VIDEOTECA DIGITAL ===")
umbral_calificacion = float(input("Ingrese la calificación mínima (1 a 10): "))
anio_limite = int(input("Ingrese el año límite de lanzamiento: "))

# Ejecución de la función y salida de resultados
total_cumplen = contar_titulos_destacados(catalogo, umbral_calificacion, anio_limite)

print("\n=== REPORTE DE RESULTADOS ===")
print(f"Criterios evaluados: Calificación >= {umbral_calificacion} y Año >= {anio_limite}")
print(f"Total de títulos que cumplen ambos criterios: {total_cumplen}")
