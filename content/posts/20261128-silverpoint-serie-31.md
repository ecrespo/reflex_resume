Title: Silverpoint, artículo 31: silverpoint en Python, Jupyter y Databricks
Date: 2026-11-28 10:15
Category: Tutorial Silverpoint
Tags: silverpoint, embed, python, pandas, jupyter, databricks, Visualización
lang: es
translation: true
Slug: silverpoint_serie_31
Authors: Ernesto Crespo
Summary: El paquete silverpoint de PyPI construye un gráfico a partir de un DataFrame de pandas, polars, pyarrow o Spark y escribe el HTML que lo dibuja, sin dependencias. En Jupyter y en Databricks el gráfico se dibuja solo como resultado de la celda.

El [artículo 30](/blog/silverpoint_serie_30) presentó `@silverpoint/embed`, el motor que dibuja un gráfico a partir de una especificación JSON. Este artículo lo lleva a Python con el paquete [`silverpoint`](https://pypi.org/project/silverpoint/) de PyPI, y lo usa en los dos cuadernos que más se ven en análisis de datos: Jupyter y Databricks. Flask y Django tienen su propio artículo, el [32](/blog/silverpoint_serie_32).

Una aclaración antes de empezar. Si estás construyendo una aplicación con Reflex, el paquete que te conviene es `reflex-silverpoint-react`, que envuelve los componentes de React con los componentes de interfaz y el panel. `silverpoint` es para todo lo demás en Python: cuadernos, Flask, Django, scripts y HTML estático.

![Tres gráficos escritos por el paquete de Python a partir de tres DataFrames: barras horizontales de victorias, una línea sobre cyanotype y un mapa de calor de carga](./images/silverpoint-host-python.png)

## Instalación

`silverpoint` necesita Python 3.10 o superior y no tiene dependencias. Los extras `flask` y `django` traen el framework correspondiente.

```shell
pip install silverpoint            # no dependencies
pip install "silverpoint[flask]"   # or [django]
# or
uv add silverpoint
```

La versión X.Y.Z del paquete incluye el archivo autónomo de `@silverpoint/embed` de la misma versión X.Y.Z (lo puedes consultar en `silverpoint.SILVERPOINT_VERSION`). En Python no se genera ninguna imagen: el paquete escribe la especificación y el HTML que la lleva, y es el motor de silverpoint el que dibuja en el navegador, igual que en React, Vue o Angular.

## Un gráfico

Cada función constructora recibe los datos, una palabra clave por rol (el nombre de una columna) y una por opción, y devuelve un objeto `Chart`. Su atributo `spec` es la especificación que dibuja `@silverpoint/embed`, construida y validada en el momento de crear el gráfico.

```python
import pandas as pd
import silverpoint

df = pd.DataFrame({"team": ["A", "B", "C"], "wins": [12, 9, 15]})
chart = silverpoint.bar_chart(df, x="team", value="wins", orientation="rows", title="Wins")

chart.spec        # the ChartSpec, a dict
chart.to_html()   # a complete, self-contained page (the script inlined; no network)
chart.to_svg()    # the library's renderToSVG bytes (needs Node 20+ on PATH)
```

Esta es la especificación que queda en `chart.spec`:

```python
{'chart': 'bar-chart',
 'data': [{'team': 'A', 'wins': 12}, {'team': 'B', 'wins': 9}, {'team': 'C', 'wins': 15}],
 'props': {'orientation': 'rows', 'title': 'Wins', 'xKey': 'team', 'valueKey': 'wins'}}
```

`Chart(slug, data, roles=…, options=…)` hace lo mismo a partir del identificador del gráfico. Las dos formas aceptan la apariencia (estilo base, sustrato, modo y paleta), `width`, `height` e `id`. Las propiedades comunes se escriben en *snake_case* (`data_table`, `footer_left`, `hatch_fill`…). Hay una excepción: la propiedad común `value`, la cifra de la cabecera de la tarjeta, se escribe `value_`, porque `value` ya es el nombre de un rol.

```python
# the same chart, by slug: roles are the columns, options the chart's props
chart = silverpoint.Chart(
    "bar-chart",
    df,
    roles={"x": "team", "value": "wins"},
    options={"orientation": "rows", "title": "Wins"},
    ground="silverpoint", substrate="green", mode="precision", palette="verdigris",
    width=480,
)

silverpoint.catalog["version"]   # the host catalog the builders are generated from
silverpoint.SILVERPOINT_VERSION   # the @silverpoint/embed version vendored
```

Hay una función por cada gráfico que se puede alimentar con una tabla: 56 de los 60. Se generan a partir del catálogo de hosts con anotaciones de tipo completas, de modo que el editor completa los roles de cada gráfico y los valores de sus opciones.

## Los datos que acepta

Filas, un diccionario de columnas, un DataFrame de pandas o de polars, una tabla de pyarrow y, en Databricks, un DataFrame de Spark o de pandas-on-Spark, o los `Row` que devuelve `collect()`. Los gráficos que se dibujan a partir de una matriz, como el mapa de calor, reciben la tabla en formato largo y el paquete la reorganiza: `row`, `column` y `value` son tres columnas.

```python
import polars as pl
import pyarrow as pa

rows = [{"team": "A", "wins": 12}, {"team": "B", "wins": 9}]   # a list of rows
columns = {"team": ["A", "B"], "wins": [12, 9]}                 # a mapping of columns

silverpoint.bar_chart(rows, x="team", value="wins")
silverpoint.bar_chart(columns, x="team", value="wins")
silverpoint.bar_chart(pl.DataFrame(columns), x="team", value="wins")
silverpoint.bar_chart(pa.table(columns), x="team", value="wins")
# dates become ISO strings; NaN and NaT become None
```

## Los errores llegan antes que el HTML

Un rol, una columna, una opción o un valor que el catálogo no conoce lanza `SpecError` al crear el gráfico, con los nombres válidos más parecidos. Nunca se escribe una página con un gráfico que no se puede dibujar.

```python
from silverpoint import SpecError

try:
    silverpoint.bar_chart(df, x="teem", value="wins")
except SpecError as error:
    print(error.kind, error)
# role the data has no column "teem" Did you mean "team"?. Columns: "team", "wins".

silverpoint.bar_chart(df, x="team", value="wins", orientation="sideways")
# SpecError: bar-chart: "sideways" is not a value of `orientation`; its values are "columns", "rows".

silverpoint.Chart("bar-chrt")
# SpecError: Unknown chart "bar-chrt". Did you mean "bar-chart"?
```

| Excepción | Cuándo |
|---|---|
| `SpecError` | Un gráfico, rol, columna, opción o valor que el catálogo no conoce; `error.kind` es `chart`, `role`, `prop`, `shape` o `value` |
| `RuntimeUnavailable` | `to_svg()` o `render="server"` sin Node 20 o superior en el PATH |
| `ValueError` | Un DataFrame de Spark con más de 10.000 filas (`SPARK_ROW_LIMIT`): agrega primero en Spark |

## Jupyter, JupyterLab y VS Code

Un gráfico como valor de una celda se dibuja solo. Cada uno es un `<iframe srcdoc>` con *sandbox* que contiene la página completa, así que no necesita un cuaderno de confianza y su hoja de estilos no se mezcla con la del cuaderno.

```python
import pandas as pd
import silverpoint

df = pd.DataFrame({"hour": ["00", "04", "08", "12", "16", "20"], "hits": [18, 11, 34, 71, 74, 62]})
silverpoint.line_chart(df, x="hour", value="hits", title="Hits per hour", curve="monotone")
# the chart is the cell's value: it draws itself in a sandboxed <iframe srcdoc>

# front ends that run scripts in outputs can share one copy of the script:
silverpoint.notebook.enable()    # shows the script once; later charts are <silverpoint-chart>
silverpoint.notebook.disable()   # back to one frame per chart
```

`silverpoint.notebook.enable()` muestra el script una sola vez y escribe los gráficos siguientes como elementos `<silverpoint-chart>`, para los entornos que ejecutan scripts en las salidas. El repositorio trae un cuaderno de ejemplo, [quickstart.ipynb](https://github.com/ecrespo/silverpoint-python/blob/main/examples/notebooks/quickstart.ipynb).

## Databricks

En Databricks, un DataFrame de Spark entra directamente en la función constructora, y el gráfico como valor de la celda se dibuja solo. Para dibujar varios gráficos en una misma celda, `displayHTML(chart.to_html(render="client"))` dibuja cada uno donde se llama.

```python
# %pip install silverpoint
from pyspark.sql import functions as F
import silverpoint

trips = spark.read.table("samples.nyctaxi.trips")
by_hour = (
    trips.groupBy(F.hour("tpep_pickup_datetime").alias("hour"))
    .agg(F.count("*").alias("trips"), F.round(F.avg("fare_amount"), 2).alias("fare"))
    .orderBy("hour")
    .withColumn("hour", F.format_string("%02d:00", "hour"))
)

# a Spark DataFrame goes straight into a builder; the chart draws itself as the cell's value
silverpoint.line_chart(by_hour, x="hour", value="trips", secondary="fare", title="Trips per pickup hour")

# several charts in one cell: displayHTML draws each where it is called
displayHTML(silverpoint.bar_chart(by_hour, x="hour", value="trips").to_html(render="client"))
```

El ejemplo usa la tabla `samples.nyctaxi.trips`, que viene con cualquier espacio de trabajo; el repositorio tiene el cuaderno listo para importar, [databricks.py](https://github.com/ecrespo/silverpoint-python/blob/main/examples/notebooks/databricks.py). Tres límites que conviene saber:

* **Filas.** Se leen como máximo 10.000 filas (`silverpoint.data.SPARK_ROW_LIMIT`) con `limit`, de modo que una tabla grande nunca llega al *driver*. Un DataFrame mayor lanza `ValueError`: agrega primero en Spark.
* **Tamaño.** Cada gráfico lleva su propia copia del script: unos 0,5 MB, 1,1 MB con 10.000 filas. La salida de una celda puede ocupar 10 MB por defecto en Runtime 17 o superior, y un cuaderno guarda unos quince gráficos antes de que Databricks deje de guardar sus revisiones.
* `silverpoint.notebook.enable()` no tiene efecto en Databricks y avisa: cada salida es un marco propio.

En los paneles AI/BI de Databricks no se puede usar; la decisión de diseño DD-072 lo deja fuera.

## HTML y SVG estáticos

Fuera de un cuaderno, `to_html()` escribe una página que se abre desde el disco, sirve para un informe o como adjunto de un correo. `to_svg()` devuelve la salida de `renderToSVG` de la librería (con `embed_fonts=True` incluye EB Garamond) y, como `render="server"`, necesita Node 20 o superior. Nunca se escribe la URL de un CDN.

```python
from pathlib import Path

# a self-contained page: the vendored script inlined, no network, opens from disk
Path("wins.html").write_text(chart.to_html())

# a fragment for a page that loads the script itself
box = chart.to_html(full_document=False, render="client")
# <div data-sp-embed><script type="application/json">{"chart":"bar-chart",…}</script></div>

# a page whose script your application serves (never a CDN), pinned by its integrity
page = chart.to_html(script="/static/silverpoint-embed.full.js", integrity="sha384-…")

silverpoint.static_path()   # the folder holding silverpoint-embed.full.js, for any framework
```

| Opción de `to_html` | Por defecto | Qué hace |
|---|---|---|
| `full_document` | `True` | Una página completa o solo el marcado del gráfico |
| `script` | `"inline"` | `"inline"` (el archivo dentro de la página), `"none"` (la página lo carga) o una URL que sirve tu aplicación |
| `render` | `"auto"` | `"server"` dibuja en Node con `renderToHTML`; `"client"` escribe solo la especificación y el script dibuja; `"auto"` usa el servidor si hay Node en el PATH |
| `title` / `lang` | el nombre del gráfico / `"en"` | El `<title>` y el `lang` de la página |
| `integrity` | `None` | El SHA-384 del script, cuando se pasa una URL |

Las imágenes de este artículo salieron así: `to_html()` de cada gráfico, abierto en un navegador.

Si la especificación viene de otro sitio, por ejemplo de `generate_code` del servidor MCP, `Chart.from_spec` la convierte en un gráfico:

```python
# a spec written elsewhere, for instance by the MCP server's generate_code
chart = silverpoint.Chart.from_spec({
    "chart": "donut-chart",
    "data": [{"name": "Rent", "value": 38}, {"name": "Food", "value": 22}],
    "props": {"nameKey": "name", "valueKey": "value", "title": "Budget"},
})
chart.to_html()
```

## Para seguir

* La guía oficial: [Python: notebooks, Flask, Django](https://silverpointweb.vercel.app/docs/python).
* El repositorio: [ecrespo/silverpoint-python](https://github.com/ecrespo/silverpoint-python), con más [ejemplos](https://github.com/ecrespo/silverpoint-python/tree/main/examples).
* El siguiente artículo, el [32](/blog/silverpoint_serie_32), pone estos gráficos en una aplicación web con Flask y con Django.
