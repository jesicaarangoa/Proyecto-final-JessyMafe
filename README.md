# 🎬 CineData

Aplicación de escritorio en **Python + Flet** para **gestionar, filtrar y visualizar** las películas mejor calificadas de IMDb.

Proyecto final de **Estructura de Datos – Técnicas de Programación (Corte III)**.

---

## ✨ Funcionalidades

| Ventana | Qué hace |
|---|---|
| 🏠 **Inicio** | Logo de la app, 3 datos generales (número de películas, rango de años y nota promedio) y una tarjeta para cada ventana. |
| ➕ **Agregar película** | Formulario con todos los campos. El código `PEL-XXX` se genera solo y cada campo se valida antes de guardar (los errores se marcan en rojo). |
| 🔍 **Consultar y modificar** | Busca por **código** (`21` o `PEL-021`) o por **nombre** (`Interstellar`). Si la encuentra, muestra sus datos en campos editables; si no existe, ofrece agregarla. |
| 🔽 **Aplicar filtros** | Panel con checkboxes, menús desplegables y campos de año. Los resultados se muestran en una tabla. |
| 📊 **Visualizar gráficos** | Dispersión, diagrama de caja (boxplot) e histograma. Se actualizan con los filtros aplicados y tienen dos paletas de color (Rosado y Dorado). |
| 📈 **Estadísticas** | Tres estadísticas, cada una con un gráfico distinto (**barras, líneas y pastel**) y una frase con la conclusión. |

### Filtros

**Básicos**
- Nota mayor al promedio
- Películas cortas (menos de 100 min)
- Popularidad alta y más de 120 min
- Un género específico

**Adicionales**
- Rango de años (desde / hasta)
- Clasificación por edades (se muestra con su significado, por ejemplo *PG-13 → Mayores de 13 años*)

### Estadísticas

1. **Barras:** promedio de nota de los 5 géneros con más películas
2. **Líneas:** número de películas por década de estreno
3. **Pastel:** porcentaje de películas por clasificación

---

## 🗂️ Datos

- **Origen:** `data/imdb_top_1000.csv`, 1000 filas del Top de IMDb.
- **Limpieza:** `notebooks/01_limpieza.ipynb`. Se eliminaron 602 filas repetidas y se crearon columnas nuevas a partir del texto original (año, duración en minutos, director, votos, recaudación, etc.).
- **Resultado:** `data/peliculas_limpio.csv`, **398 películas únicas** (1920 a 2020).

| Columna | Equivalente en la guía | Descripción |
|---|---|---|
| `Titulo` | Nombre | Título de la película |
| `Genero` | Categoría | Género principal |
| `Nota` | Precio unitario | Calificación IMDb (0 a 10) |
| `Duracion` | Cantidad en stock | Duración en minutos |
| `Director` | Proveedor | Director |
| `Popularidad` | Nivel de demanda | Alta / Media / Baja (los votos divididos en 3 grupos iguales) |
| `Codigo` | *Adicional* | Identificador único `PEL-001`, `PEL-002`… |
| `Año` | *Adicional* | Año de estreno |
| `Clasificacion` | *Adicional* | Clasificación por edades (R, PG-13, …) |
| `Metascore` | *Adicional* | Puntaje de la crítica (0 a 100) |
| `Recaudacion` | *Adicional* | Taquilla en millones de USD |
| `Votos` | *Adicional* | Número de votos en IMDb |

---

## ⚙️ Instalación y ejecución

**Requisitos:** Python 3.10 o superior.

```bash
# 1. Clonar el repositorio
git clone https://github.com/jesicaarangoa/Proyecto-final-JessyMafe.git
cd Proyecto-final-JessyMafe

# 2. Instalar las librerías
pip install -r requirements.txt

# 3. Ejecutar la app
python src/app.py
```

En VS Code también se puede abrir `src/app.py` y presionar ▷.

---

## 🧱 Estructura del proyecto

```
Proyecto-final-JessyMafe/
├── data/
│   ├── imdb_top_1000.csv        # datos originales
│   └── peliculas_limpio.csv     # datos limpios que usa la app
├── notebooks/
│   └── 01_limpieza.ipynb        # limpieza de los datos con Pandas
├── src/
│   ├── app.py                   # ▶ EMPIEZA AQUÍ: abre la ventana y cambia de pantalla
│   ├── colores.py               # colores de la app y paletas de los gráficos
│   ├── manejo_datos.py          # Pandas: cargar, guardar, buscar, agregar, modificar y filtrar
│   ├── crear_graficos.py        # Matplotlib: gráficos y estadísticas
│   ├── piezas_comunes.py        # piezas reutilizables: botones, tarjetas, formulario y validación
│   ├── assets/
│   │   └── logo.png             # imagen de la ventana de inicio
│   └── pantallas/               # un archivo por ventana
│       ├── p1_inicio.py
│       ├── p2_agregar.py
│       ├── p3_consultar.py
│       ├── p4_filtros.py
│       ├── p5_graficos.py
│       └── p6_estadisticas.py
├── requirements.txt
└── README.md
```

**¿Cómo se conecta todo?** `app.py` guarda en un diccionario el nombre de cada pantalla y la función que la dibuja. La función `navegar("filtros")` borra la pantalla actual y dibuja la nueva. Cada pantalla recibe `navegar` para moverse a otra sin importarse entre ellas.

---

## 🛠️ Tecnologías

- **Python**
- **Flet**: interfaz gráfica
- **Pandas**: manejo de los datos (DataFrame)
- **Matplotlib**: gráficos
- **Git y GitHub**: control de versiones (commits por turnos entre las dos integrantes)

---

## 👩‍💻 Autoras

- **Jesica Arango**: [@jesicaarangoa](https://github.com/jesicaarangoa)
- **María Fernanda González**: [@mariagonzalezh-commits](https://github.com/mariagonzalezh-commits)

Profesor: Oscar Stiven Morales Zapata
