Title: Silverpoint, artículo 32: silverpoint en Flask y Django
Date: 2026-11-28 10:30
Category: Tutorial Silverpoint
Tags: silverpoint, embed, python, flask, django, Visualización
lang: es
translation: true
Slug: silverpoint_serie_32
Authors: Ernesto Crespo
Summary: Los extras flask y django del paquete silverpoint sirven el script desde tu propia aplicación y añaden dos funciones de plantilla, una para el script y otra para el gráfico. El marcado no lleva script ni estilos en línea, así que funciona con una política de seguridad estricta.

El [artículo 31](/blog/silverpoint_serie_31) presentó el paquete `silverpoint` de Python. Este artículo lo lleva a una aplicación web: Flask y Django. Los dos usan la misma idea. La aplicación sirve el archivo autónomo de `@silverpoint/embed`, que viene dentro del paquete, y dos funciones de plantilla escriben el `<script>` y el gráfico.

![Un gráfico de barras horizontales de victorias por equipo, como lo dibuja una página de Flask o de Django](./images/silverpoint-host-flask-django.png)

## Instalación

```shell
pip install "silverpoint[flask]"   # or [django]
```

El extra solo añade el framework. Lo que importa es el submódulo: `silverpoint.contrib.flask` o `silverpoint.contrib.django`.

## Flask

`Silverpoint(app)`, o `Silverpoint().init_app(app)` si usas una fábrica de aplicaciones, hace dos cosas:

* Sirve el script en `/_silverpoint/` con caché inmutable de un año.
* Añade dos funciones globales a Jinja: `silverpoint_script()` y `silverpoint_chart(chart)`, que también acepta una especificación en forma de diccionario.

```python
from flask import Flask, render_template_string
import silverpoint
from silverpoint.contrib.flask import Silverpoint

app = Flask(__name__)
Silverpoint(app)  # serves the script at /_silverpoint/, immutable, and adds two Jinja globals

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Wins</title>{{ silverpoint_script() }}</head>
<body><h1>Wins per team</h1>{{ silverpoint_chart(chart) }}</body></html>"""


@app.after_request
def csp(response):
    response.headers["Content-Security-Policy"] = "script-src 'self'; style-src 'self'"
    return response


@app.route("/")
def index():
    rows = [{"team": "A", "wins": 12}, {"team": "B", "wins": 9}, {"team": "C", "wins": 15}]
    chart = silverpoint.bar_chart(rows, x="team", value="wins", title="Wins", orientation="rows")
    return render_template_string(PAGE, chart=chart)
```

Fíjate en la cabecera `Content-Security-Policy`. El ejemplo la pone a propósito: `script-src 'self'; style-src 'self'` prohíbe cualquier script o estilo en línea, y el gráfico se dibuja igual.

## Django

En Django, el script es un archivo estático más. Añade la aplicación a `INSTALLED_APPS`, junto a `django.contrib.staticfiles`, y `collectstatic` lo copiará con el resto:

```python
# settings.py
INSTALLED_APPS = [
    "django.contrib.staticfiles",
    "silverpoint.contrib.django",   # the template tags and the script as a static file
    # …
]
```

La vista construye el gráfico como en cualquier script de Python:

```python
# views.py
from django.shortcuts import render
import silverpoint


def index(request):
    rows = [{"team": "A", "wins": 12}, {"team": "B", "wins": 9}, {"team": "C", "wins": 15}]
    chart = silverpoint.bar_chart(rows, x="team", value="wins", title="Wins", orientation="rows")
    return render(request, "index.html", {"chart": chart})
```

Y la plantilla carga la biblioteca de etiquetas y usa sus dos etiquetas:

```html
{% load silverpoint %}<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Wins</title>{% silverpoint_script %}</head>
<body><h1>Wins per team</h1>{% silverpoint_chart chart %}</body></html>
```

## Por qué funciona con una CSP estricta

El marcado que escriben Flask y Django no lleva script ni estilos en línea. La especificación viaja en un `<script type="application/json">`, que el navegador no ejecuta, y el script de silverpoint se carga desde el mismo origen. Por eso los dos ejemplos funcionan con `Content-Security-Policy: script-src 'self'; style-src 'self'`.

Dos detalles que te ahorras:

* **Sin CDN.** El script lo sirve tu aplicación; ninguna página depende de un tercero.
* **Errores antes de responder.** Como el gráfico se valida al crearlo, una columna mal escrita lanza `SpecError` en la vista, con el nombre válido más parecido, y nunca llega al navegador una página con un gráfico roto.

## Cualquier otro framework

Si usas otro framework de Python (FastAPI, Starlette, Litestar…), `silverpoint.static_path()` te da la carpeta que contiene `silverpoint-embed.full.js` para servirla como estática, y `chart.to_html(full_document=False, render="client")` te da el fragmento que va en la plantilla. La receta es la misma que siguen los dos módulos de este artículo: servir el archivo desde tu origen y escribir el gráfico como marcado.

## Para seguir

* La guía oficial: [Python: notebooks, Flask, Django](https://silverpointweb.vercel.app/docs/python), secciones Flask y Django.
* El repositorio: [ecrespo/silverpoint-python](https://github.com/ecrespo/silverpoint-python).
* El siguiente artículo, el [33](/blog/silverpoint_serie_33), sale del código: gráficos de silverpoint como nodos de KNIME.
