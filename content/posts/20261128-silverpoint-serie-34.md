Title: Silverpoint, artículo 34: silverpoint en n8n
Date: 2026-11-28 11:00
Category: Tutorial Silverpoint
Tags: silverpoint, embed, n8n, automatización, Visualización
lang: es
translation: true
Slug: silverpoint_serie_34
Authors: Ernesto Crespo
Summary: n8n-nodes-silverpoint es un nodo de la comunidad para n8n que dibuja un gráfico a partir de los elementos de un flujo, como SVG o como HTML, sin credenciales ni servicios externos. Con un vídeo del flujo construido desde un lienzo vacío.

[n8n](https://n8n.io/) automatiza flujos de trabajo uniendo nodos: leer una base de datos, llamar a una API, enviar un correo. El nodo de la comunidad [n8n-nodes-silverpoint](https://github.com/ecrespo/n8n-nodes-silverpoint) añade uno más: convierte los elementos que pasan por el flujo en un gráfico terminado, como SVG o como HTML.

No pide credenciales ni llama a ningún servicio. El gráfico lo dibuja dentro del nodo el propio motor de silverpoint, `@silverpoint/embed` 0.11.1, incluido en el paquete (el motor lo vimos en el [artículo 30](/blog/silverpoint_serie_30)). También funciona como herramienta para un agente de IA: el modelo le pasa las filas y, para cada rol, el nombre de un campo.

## Míralo construido

El vídeo construye un flujo desde un lienzo vacío en n8n 2.31: instala el nodo, dibuja seis meses de ventas como un gráfico de barras en SVG, ajusta las opciones del catálogo, dibuja un gráfico de área en HTML sobre cyanotype y un donut a partir de un campo, explica un error y sirve el gráfico interactivo desde un webhook. Dura 1 minuto y 42 segundos y tiene subtítulos en español y en inglés.

<video controls preload="metadata" playsinline width="100%" poster="/blog/video/n8n-nodes-silverpoint-demo.jpg">
<source src="/blog/video/n8n-nodes-silverpoint-demo.mp4" type="video/mp4">
<track kind="captions" src="/blog/video/n8n-nodes-silverpoint-demo.es.vtt" srclang="es" label="Español" default>
<track kind="captions" src="/blog/video/n8n-nodes-silverpoint-demo.en.vtt" srclang="en" label="English">
</video>

*Narración: voz generada con IA (Kokoro, ejecutado en local). El vídeo es el mismo que aparece en la [guía de n8n](https://silverpointweb.vercel.app/docs/hosts/n8n) de la documentación.*

Los datos del vídeo son seis elementos, uno por mes, con ingresos y costes. Este es el gráfico de barras que sale de ellos, con `revenue` como valor y `cost` como segunda serie:

![Gráfico de barras tramadas de ingresos y costes de enero a junio, como lo dibuja el nodo Silverpoint](./images/silverpoint-host-n8n.png)

## Requisitos e instalación

Necesitas una instancia de n8n autoalojada que permita nodos de la comunidad. No hace falta ninguna credencial.

En n8n: *Settings → Community Nodes → Install*, y el paquete `n8n-nodes-silverpoint`.

## El nodo

| Parámetro | Qué hace |
|---|---|
| *Chart* | Cualquiera de los 56 gráficos que se alimentan con una tabla, agrupados por familia (`Bars: Bar Chart`…) |
| Campos de rol | Uno por cada rol del gráfico elegido: el nombre del campo que lo contiene (`team`, `wins`). Algunos roles aceptan varios nombres separados por comas; se pueden usar expresiones |
| *Options* | Las opciones propias del gráfico (curva, orientación…) y las comunes (título…) |
| *Rows* | *From Items*: el JSON de cada elemento de entrada es una fila, y sale un gráfico para todos. *From a Field*: una lista de filas en un campo de cada elemento, y sale un gráfico por elemento |
| *Ground*, *Substrate*, *Appearance*, *Size* | El papel, su tono, el modo tinta o `precision`, la paleta, el ancho y el alto |
| *Output* | *SVG* (una propiedad binaria `image/svg+xml` y, si quieres, el marcado en `svg`), *HTML* (una página estática en `html`) o *Interactive HTML* (la página con el script incluido: teclado, puntero y cambio de tamaño) |
| *Embed Fonts* | Incluye EB Garamond, para que la salida se vea igual en cualquier sitio |

Cada elemento de salida lleva `chart`, `id` y los avisos del dibujo en `diagnostics`. Si falta un rol, el campo no existe o la opción es desconocida, el nodo se detiene con un mensaje que nombra el parámetro que hay que corregir. Con *Continue On Fail*, ese mensaje pasa a ser el `error` del elemento y el flujo sigue.

## Tres flujos

* **Un gráfico en un correo.** *Postgres* (una fila por equipo) → *Silverpoint* (Bar chart, `x` = `team`, `value` = `wins`, salida SVG, *Embed Fonts* activado) → *Send Email* con la propiedad binaria `data` como adjunto.
* **Un gráfico en un archivo.** *HTTP Request* que devuelve `{ "rows": [...] }` → *Silverpoint* (*Rows From a Field* `rows`, Line chart) → *Write Binary File* en `/data/charts/{{ $json.id }}.svg`.
* **Un informe HTML.** *Google Sheets* → *Silverpoint* (salida *Interactive HTML*) → *Respond to Webhook* con `{{ $json.html }}` como `text/html`.

Así se ve el nodo en el JSON de un flujo: un gráfico de barras a partir de los elementos, en SVG y con el marcado también en `svg`.

```json
{
  "name": "Chart SVG",
  "type": "n8n-nodes-silverpoint.silverpoint",
  "typeVersion": 1,
  "parameters": {
    "chart": "bar-chart",
    "barChartX": "team",
    "barChartValue": "wins",
    "barChartOptions": { "title": "Wins" },
    "output": "svg",
    "alsoAsText": true,
    "chartId": "wins"
  }
}
```

Y un gráfico por elemento, a partir de la lista que hay en `rows`:

```json
{
  "name": "Chart From Field",
  "type": "n8n-nodes-silverpoint.silverpoint",
  "typeVersion": 1,
  "parameters": {
    "chart": "line-chart",
    "source": "field",
    "field": "rows",
    "lineChartX": "team",
    "lineChartValue": "wins",
    "output": "svg"
  }
}
```

El repositorio trae [`examples/local-run.workflow.json`](https://github.com/ecrespo/n8n-nodes-silverpoint/blob/main/examples/local-run.workflow.json) con todas las salidas: SVG, HTML, HTML interactivo, filas desde un campo y un error con *Continue On Fail*. Se importa con *Workflow → Import from File*.

## El nodo como herramienta de un agente

En un flujo con un agente de IA, el nodo se puede conectar como herramienta. El modelo no tiene que escribir SVG ni conocer silverpoint: le pasa las filas y, para cada rol, el nombre del campo, y recibe el gráfico terminado. Los mismos mensajes de error que ves en el editor le dicen al modelo qué parámetro corregir.

## Para seguir

* La guía oficial: [silverpoint in n8n](https://silverpointweb.vercel.app/docs/hosts/n8n).
* El repositorio: [ecrespo/n8n-nodes-silverpoint](https://github.com/ecrespo/n8n-nodes-silverpoint), y el paquete en [npm](https://www.npmjs.com/package/n8n-nodes-silverpoint).
* El siguiente artículo, el [35](/blog/silverpoint_serie_35), pasa a las herramientas de BI con Apache Superset.
