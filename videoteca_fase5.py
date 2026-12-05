def contar_titulos_destacados(catalogo, umbral_calificacion, anio_limite):
    """
    Cuenta cuántos títulos del catálogo cumplen simultáneamente:
    - Calificación >= umbral_calificacion
    - Año de lanzamiento >= anio_limite
    """
    total_cumplen = 0

    for pelicula in catalogo:
        anio = pelicula[1]
        calificacion = pelicula[2]

        if calificacion >= umbral_calificacion and anio >= anio_limite:
            total_cumplen += 1

    return total_cumplen


def mostrar_catalogo(catalogo):
    """Muestra los títulos registrados en la matriz de la videoteca."""
    print("\n--- Catálogo de la videoteca (Thriller) ---")
    for fila in catalogo:
        titulo, anio, calificacion, genero = fila
        print(f"Título: {titulo} | Año: {anio} | Calificación: {calificacion}/10 | Género: {genero}")


def main():
    # Matriz con 7 títulos (formato: [Título, Año de lanzamiento, Calificación (1 a 10), Género])
    videoteca_thriller = [
        ["La sombra del silencio", 2025, 8.6, "Thriller"],
        ["Código nocturno", 2024, 9.0, "Thriller"],
        ["El último testigo", 2025, 7.4, "Thriller"],
        ["Cámara oculta", 2026, 8.2, "Thriller"],
        ["Al filo de la medianoche", 2022, 8.8, "Thriller"],
        ["El pacto invisible", 2025, 8.0, "Thriller"],
        ["Ruta sin retorno", 2023, 6.5, "Thriller"],
    ]

    umbral_calificacion = 8.0
    anio_limite = 2025

    mostrar_catalogo(videoteca_thriller)
    cantidad_cumplen = contar_titulos_destacados(
        videoteca_thriller, umbral_calificacion, anio_limite
    )

    print(f"\nCriterios: Calificación >= {umbral_calificacion} y Año >= {anio_limite}")
    print(f"Total de títulos que cumplen ambos criterios: {cantidad_cumplen}")


if __name__ == "__main__":
    main()