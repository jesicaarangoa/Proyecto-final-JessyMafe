# ============================================================
# pantallas/p6_estadisticas.py
# Pantalla ESTADÍSTICAS: 3 estadísticas del dataset completo,
# cada una con un gráfico distinto (barras, líneas y pastel)
# y una frase con la conclusión.
# ============================================================
import flet as ft                                                   # librería para la interfaz

from colores import CIRUELA, MALVA, LILA_BORDE, GRIS_MALVA, BLANCO
import manejo_datos as datos                                        # datos.df: todas las películas
from crear_graficos import crear_estadisticas                       # crea las 3 imágenes con su conclusión
from piezas_comunes import barra_superior


def tarjeta_estadistica(titulo, imagen, conclusion):                # recuadro blanco: título + gráfico + conclusión
    return ft.Container(
        bgcolor=BLANCO,
        border=ft.Border.all(1, LILA_BORDE),
        border_radius=10,
        padding=12,
        content=ft.Column(spacing=8, horizontal_alignment=ft.CrossAxisAlignment.CENTER, controls=[
            ft.Text(titulo, size=15, weight=ft.FontWeight.W_500, color=MALVA),
            ft.Image(src=imagen, width=470),
            ft.Text(conclusion, size=14, color=CIRUELA, weight=ft.FontWeight.W_500),
        ]),
    )


def mostrar(page, navegar):
    df = datos.df                                                   # la versión más nueva de los datos
    (barras, txt_barras), (lineas, txt_lineas), (pastel, txt_pastel) = crear_estadisticas(df)

    page.add(
        barra_superior("Estadísticas", "Barras, líneas y pastel", navegar),
        ft.Container(
            padding=28,
            content=ft.Column(
                spacing=18,
                horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                controls=[
                    ft.Text(f"Calculadas con las {len(df)} películas del dataset", size=14, color=GRIS_MALVA),
                    ft.Row(wrap=True, spacing=16, run_spacing=16, alignment=ft.MainAxisAlignment.CENTER, controls=[
                        tarjeta_estadistica("1 · Calificación por género", barras, txt_barras),
                        tarjeta_estadistica("2 · Películas por década", lineas, txt_lineas),
                        tarjeta_estadistica("3 · Clasificación por edades", pastel, txt_pastel),
                    ]),
                ],
            ),
        ),
    )