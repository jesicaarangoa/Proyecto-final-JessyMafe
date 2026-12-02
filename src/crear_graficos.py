# ============================================================
# crear_graficos.py
# Dibuja los gráficos con Matplotlib (nada de pantallas).
# Cada gráfico se convierte en una imagen PNG que la pantalla muestra.
#   - crear_graficos()     → pantalla GRÁFICOS: dispersión, caja e histograma
#   - crear_estadisticas() → pantalla ESTADÍSTICAS: barras, líneas y pastel
# ============================================================
import io                                                           # para guardar imágenes en memoria
import matplotlib                                                   # para los gráficos
matplotlib.use("Agg")                                               # dibuja en memoria, sin abrir ventanas aparte
import matplotlib.pyplot as plt

from colores import PALETAS, CIRUELA, MALVA                         # paletas Rosado/Dorado y colores de la app
import manejo_datos as datos                                        # para el significado de las clasificaciones


def figura_a_png(fig):                                              # convierte una figura de Matplotlib en imagen PNG
    memoria = io.BytesIO()                                          # un "archivo" que vive en la memoria
    fig.tight_layout()                                              # acomoda márgenes para que nada se corte
    fig.savefig(memoria, format="png", dpi=100)                     # guarda la figura como PNG
    plt.close(fig)                                                  # libera la memoria de la figura
    return memoria.getvalue()                                       # devuelve los bytes de la imagen


# ============================================================
# GRÁFICOS (punto 8 de la guía): cambian con los filtros y la paleta
# ============================================================
def crear_graficos(tabla, paleta="Rosado"):                         # devuelve las 3 imágenes: dispersión, caja, histograma
    fuerte, suave = PALETAS.get(paleta, PALETAS["Rosado"])          # si el nombre no existe, usa Rosado

    # 1. Dispersión: nota según el año
    fig, ax = plt.subplots(figsize=(5.2, 3.8))
    ax.scatter(tabla["Año"], tabla["Nota"], color=fuerte, alpha=0.6, edgecolors="white", linewidths=0.5)
    ax.set_title("Nota según el año de estreno")
    ax.set_xlabel("Año")
    ax.set_ylabel("Nota IMDb")
    ax.grid(alpha=0.3)
    dispersion = figura_a_png(fig)

    # 2. Caja (boxplot): distribución de la nota por género (los 5 géneros con más películas)
    top = tabla["Genero"].value_counts().head(5).index             # los 5 géneros más comunes
    grupos = [tabla[tabla["Genero"] == g]["Nota"] for g in top]     # las notas de cada género
    fig, ax = plt.subplots(figsize=(5.2, 3.8))
    ax.boxplot(grupos, patch_artist=True,
               boxprops=dict(facecolor=suave, edgecolor=fuerte),    # cajas con relleno suave y borde fuerte
               medianprops=dict(color="#1E1C24", linewidth=2),      # mediana en negro
               whiskerprops=dict(color=fuerte), capprops=dict(color=fuerte),
               flierprops=dict(markeredgecolor=fuerte))
    ax.set_xticks(range(1, len(top) + 1), list(top))                # nombre de cada género debajo de su caja
    ax.set_title("Nota por género (5 más comunes)")
    ax.set_xlabel("Género")
    ax.set_ylabel("Nota IMDb")
    ax.grid(axis="y", alpha=0.3)
    caja = figura_a_png(fig)

    # 3. Histograma: distribución de la duración
    fig, ax = plt.subplots(figsize=(5.2, 3.8))
    ax.hist(tabla["Duracion"], bins=12, color=fuerte, edgecolor="white")
    ax.set_title("Distribución de la duración")
    ax.set_xlabel("Duración (minutos)")
    ax.set_ylabel("Número de películas")
    ax.grid(axis="y", alpha=0.3)
    histograma = figura_a_png(fig)

    return [dispersion, caja, histograma]


# ============================================================
# ESTADÍSTICAS (punto 9 de la guía): 3 estadísticas, 3 tipos de gráfico
# Cada una devuelve (imagen, conclusión en una frase).
# ============================================================
def crear_estadisticas(tabla):
    # 1. BARRAS: promedio de nota por género (los 5 géneros con más películas)
    top = tabla["Genero"].value_counts().head(5).index             # los 5 géneros más comunes
    promedios = (tabla[tabla["Genero"].isin(top)]                   # solo esas películas
                 .groupby("Genero")["Nota"].mean()                  # promedio de nota de cada género
                 .sort_values(ascending=False))                     # de mayor a menor
    fig, ax = plt.subplots(figsize=(5.2, 3.8))
    dibujo = ax.bar(list(promedios.index), promedios.values, color=MALVA)
    ax.bar_label(dibujo, fmt="%.2f", padding=3)                     # escribe el promedio sobre cada barra
    ax.set_ylim(0, 10)                                              # escala completa de IMDb, desde cero
    ax.set_title("Promedio de nota por género (5 más comunes)", fontsize=11)
    ax.set_xlabel("Género")
    ax.set_ylabel("Nota IMDb promedio")
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)                                          # la cuadrícula queda detrás de las barras
    barras = figura_a_png(fig)
    texto_barras = f"Mejor promedio: {promedios.index[0]} ({promedios.iloc[0]:.2f})"

    # 2. LÍNEAS: cuántas películas hay de cada década
    decadas = (tabla["Año"] // 10) * 10                             # 1994 → 1990, 2003 → 2000
    por_decada = decadas[decadas < 2020].value_counts().sort_index()   # 2020 se quita: es una década incompleta
    fig, ax = plt.subplots(figsize=(5.2, 3.8))
    ax.plot(por_decada.index, por_decada.values, color=MALVA, marker="o", linewidth=2)
    ax.set_xticks(list(por_decada.index), [f"{d}s" for d in por_decada.index], rotation=45)
    ax.set_title("Películas por década de estreno")
    ax.set_xlabel("Década")
    ax.set_ylabel("Número de películas")
    ax.grid(alpha=0.3)
    lineas = figura_a_png(fig)
    texto_lineas = f"Década con más películas: {por_decada.idxmax()}s ({por_decada.max()})"

    # 3. PASTEL: qué porcentaje tiene cada clasificación (las 4 más comunes + "Otras")
    conteo = tabla["Clasificacion"].value_counts()
    partes = conteo.head(4)                                         # las 4 clasificaciones más comunes
    otras = conteo.iloc[4:].sum()                                   # el resto se suma en "Otras"
    if otras > 0:
        partes["Otras"] = otras
    nombres = [f"{datos.significado(c)} ({c})" if c != "Otras" else "Otras" for c in partes.index]
    colores = [CIRUELA, MALVA, "#B07CC0", "#D9BFE3", "#E6D7EA"][:len(partes)]
    fig, ax = plt.subplots(figsize=(5.2, 3.8))
    _, _, porcentajes = ax.pie(partes.values, colors=colores, autopct="%1.0f%%", startangle=90,
                               wedgeprops=dict(edgecolor="white"), pctdistance=0.75)
    for i, p in enumerate(porcentajes):                             # texto blanco en las porciones oscuras
        p.set_color("white" if i < 2 else CIRUELA)
    ax.legend(nombres, loc="upper center", bbox_to_anchor=(0.5, 0), ncol=2,     # leyenda debajo, en 2 columnas
              fontsize=8, frameon=False)
    ax.set_title("Películas por clasificación")
    pastel = figura_a_png(fig)
    mas_comun = conteo.index[0]
    texto_pastel = (f"Más común: {datos.significado(mas_comun)} ({mas_comun}), "
                    f"{conteo.iloc[0] / len(tabla) * 100:.0f} %")

    return [(barras, texto_barras), (lineas, texto_lineas), (pastel, texto_pastel)]