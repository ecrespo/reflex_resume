Title: Silverpoint, artículo 30: silverpoint embed, un gráfico en cualquier página
Date: 2026-11-28 10:00
Category: Tutorial Silverpoint
Tags: silverpoint, embed, html, javascript, python, Visualización
lang: es
translation: true
Slug: silverpoint_serie_30
Authors: Ernesto Crespo
Summary: silverpoint 0.11 trae @silverpoint/embed, un décimo paquete que dibuja cualquiera de los 60 gráficos a partir de una especificación JSON, fuera de React, Vue, Angular y Reflex: en una página HTML sin framework, en un servidor, en un flujo, en una herramienta de BI, en un cuaderno o en un CMS.

Hasta la versión 0.10, para dibujar un gráfico de [silverpoint](https://github.com/ecrespo/silverpoint) necesitabas una aplicación en React, Vue, Angular o Reflex. La versión 0.11 quita ese requisito con un paquete nuevo, `@silverpoint/embed`, y con él llegan doce integraciones con otras herramientas, a las que la documentación llama *hosts*: Power BI, Tableau, KNIME, n8n, Apache Superset, Plone y Python con Flask, Django, Jupyter y Databricks.

Este artículo abre una segunda parte de la serie. Explica el paquete `@silverpoint/embed`, y los ocho artículos siguientes cuentan cada host, uno por uno. Todo lo que aparece corresponde a silverpoint 0.11.2, publicada el 28 de noviembre de 2026, versión en la que las doce integraciones quedaron marcadas como publicadas.

![Dos gráficos dibujados por el motor de silverpoint a partir de una especificación JSON: barras tramadas de victorias por equipo y un donut de presupuesto](./images/silverpoint-embed.png)

## ¿Embed o adaptador?

La regla es corta:

* Si tu aplicación es React, Vue, Angular o Reflex, usa el adaptador de siempre (`@silverpoint/react`, `@silverpoint/vue`, `@silverpoint/angular` o `reflex-silverpoint-react`).
* Para todo lo demás, usa `@silverpoint/embed`: una página HTML sin framework, un servidor, un nodo de un flujo de trabajo, una herramienta de BI, un cuaderno o un CMS.

No es una versión reducida. `@silverpoint/embed` usa el mismo motor que los adaptadores, así que el dibujo, la lectura con teclado y el modo `precision` son los mismos. El servidor MCP de silverpoint, que vimos en el [artículo 28](/blog/silverpoint_serie_28), ya dibuja sus gráficos con él.

```shell
npm install @silverpoint/embed
# the standalone files are in node_modules/@silverpoint/embed/dist/:
cp node_modules/@silverpoint/embed/dist/silverpoint-embed.full.js public/vendor/
cp node_modules/@silverpoint/embed/dist/integrity.json public/vendor/
```

## Un gráfico es una especificación

Un solo objeto JSON dibuja cualquiera de los 60 gráficos. Solo `chart` es obligatorio:

```json
{ "chart": "bar-chart",
  "data": [{ "team": "A", "wins": 12 }, { "team": "B", "wins": 9 }],
  "props": { "xKey": "team", "valueKey": "wins", "title": "Wins" },
  "width": 480, "ground": "silverpoint", "substrate": "cream", "mode": "ink", "palette": "sepia" }
```

| Campo | Tipo | Qué es |
|---|---|---|
| `chart` | texto, obligatorio | El identificador del gráfico: uno de los 60 (`bar-chart`, `donut-chart`…) |
| `data` | lista | Las filas; sin ellas el gráfico dibuja sus datos de demostración |
| `props` | objeto | Las propiedades del gráfico y las comunes de la vista (`title`, `badge`, `dataTable`, `seed`, `hatchFill`…) |
| `width` / `height` | número | De 160 a 1600 de ancho y de 90 a 1200 de alto |
| `ground` / `substrate` | texto | `silverpoint` (con `cream`, `green`, `blue` u `ochre`) o `cyanotype` (con `prussian`) |
| `mode` | `ink` o `precision` | Tinta por defecto |
| `palette` | texto u objeto | El nombre de una paleta (`sepia`…) o una paleta propia |

`validateSpec` dice por qué una especificación no se puede dibujar: JSON mal formado, un campo que la especificación no tiene, un gráfico desconocido (con los identificadores más parecidos), una propiedad no declarada, un tamaño fuera de rango o una especificación de más de 2 MB, que se informa con el código `SP030`.

## En una página: un archivo y un elemento

En una página HTML sin framework basta un archivo y una etiqueta. El script define el elemento `<silverpoint-chart>`, que lleva la especificación dentro de un `<script type="application/json">`, y además monta cada caja marcada con `data-sp-embed` cuando la página termina de cargarse:

```html
<script src="/vendor/silverpoint-embed.full.js"
        integrity="sha384-…"
        crossorigin="anonymous"></script>

<silverpoint-chart>
  <script type="application/json">
    { "chart": "donut-chart", "props": { "title": "Budget" } }
  </script>
</silverpoint-chart>

<!-- or a box the script mounts once the page is parsed -->
<div data-sp-embed>
  <script type="application/json">{ "chart": "line-chart", "width": 480 }</script>
</div>
```

El script no abre conexiones, no evalúa texto como código y no escribe en el almacenamiento del navegador. Por eso funciona con una política de seguridad estricta, `script-src 'self'; style-src 'self'`, y dentro de un `<iframe sandbox="allow-scripts">`. El archivo lo sirves tú, sin CDN, y lo fijas con el hash SHA-384 que trae `integrity.json`.

| Archivo | Qué es | Tamaño máximo con gzip |
|---|---|---|
| `silverpoint-embed.js` / `.mjs` | El script (global `Silverpoint`) o el módulo ES | 140 kB |
| `silverpoint-embed.full.js` / `.full.mjs` | Lo mismo con los tres cortes de EB Garamond incluidos | 220 kB |

Si la especificación es inválida, la página no se rompe: el gráfico dibuja una figura de error que nombra el problema y emite el diagnóstico `SP031`.

## La API de cliente

Cuando la página tiene que controlar el gráfico, `mount(target, spec, options)` devuelve un manejador con `update`, `destroy`, `getGeometry` y `toSVGString`. Los callbacks `onActiveChange`, `onSelect` y `onDiagnostic`, y los eventos `sp-activechange`, `sp-select` y `sp-diagnostic`, que suben por el DOM, cuentan lo que hace el lector. `hostAppearance` elige el estilo base, el sustrato y el modo que mejor van con el fondo de la herramienta que aloja el gráfico.

```ts
import { mount, hostAppearance } from '@silverpoint/embed/client';

const chart = mount(document.querySelector('#hits'), {
  chart: 'line-chart',
  data: rows,
  props: { xKey: 'hour', valueKey: 'hits', title: 'Hits per hour' },
}, {
  // the host's theme, under the spec's own fields
  appearance: hostAppearance({ background: '#0b2a4a' }),
  onActiveChange: (item) => console.log(item?.datum, item?.value),
  onSelect: (item) => console.log('selected', item.datum),
});

chart.update({ chart: 'line-chart', data: newRows });
const svg = chart.toSVGString({ standalone: true }); // the ground's stylesheet inside
chart.destroy();

// or listen to the bubbling events of every chart on the page
document.addEventListener('sp-activechange', (event) => console.log(event.detail));
```

## En un servidor o en un flujo

`renderToSVG` y `renderToHTML` corren en Node sin DOM y devuelven exactamente los mismos bytes para la misma especificación. `renderToHTML` escribe la raíz accesible del gráfico, completa aunque no haya script; con la opción `interactive` añade la especificación en JSON para que un cliente en la página la adopte.

```ts
import { renderToHTML, renderToSVG, validateSpec } from '@silverpoint/embed';

const checked = validateSpec(input);          // why a spec cannot render, before rendering it
if (!checked.ok) throw new Error(checked.error.message);

const svg = renderToSVG({ chart: 'line-chart', props: { title: 'Hits' } });
if (svg.ok) writeFileSync('hits.svg', svg.value.svg);   // the MCP server's render_chart

// a whole document, complete with no script; `interactive` adds the spec for a client to adopt
const page = renderToHTML({ chart: 'line-chart' }, { as: 'document' });
```

## Desde una tabla: el catálogo de hosts

Las herramientas de BI, los flujos y los CMS no piensan en propiedades de React: piensan en tablas y columnas. Para ellas existe `host-catalog.json`, que describe cada gráfico que se puede alimentar con una tabla: sus roles (`dimension`, `measure` y `temporal`), sus opciones y los valores de apariencia. Con él, el panel de propiedades de una herramienta de BI se genera, no se escribe a mano.

`specFromTable` une las columnas de una tabla con los roles de un gráfico. Solo une: no agrega, no ordena ni filtra, eso lo hace la herramienta.

```ts
import { HOST_CATALOG, specFromTable } from '@silverpoint/embed/hosts';

const spec = specFromTable({
  chart: 'heatmap-chart',
  table: { rows: [{ day: 'Mon', hour: '09', load: 12 }, { day: 'Mon', hour: '10', load: 34 }] },
  roles: { row: 'day', column: 'hour', value: 'load' },
});
```

Cuatro gráficos no se alimentan de una tabla: la órbita, las filas de *sparklines*, la volvela y el *treemap* en rejilla. Por eso las integraciones con BI hablan de 56 gráficos y no de 60.

## Las doce integraciones

| Host | Tipo | A través de | Paquete | Artículo |
|---|---|---|---|---|
| Python | lenguaje | embed | `silverpoint` | [31](/blog/silverpoint_serie_31) |
| Jupyter | cuaderno | python | `silverpoint` | [31](/blog/silverpoint_serie_31) |
| Databricks | cuaderno | python | `silverpoint` | [31](/blog/silverpoint_serie_31) |
| Flask | web | python | `silverpoint[flask]` | [32](/blog/silverpoint_serie_32) |
| Django | web | python | `silverpoint[django]` | [32](/blog/silverpoint_serie_32) |
| KNIME | flujo | python | `silverpoint-knime` | [33](/blog/silverpoint_serie_33) |
| n8n | flujo | embed | `n8n-nodes-silverpoint` | [34](/blog/silverpoint_serie_34) |
| Apache Superset | BI | react | `superset-plugin-chart-silverpoint` | [35](/blog/silverpoint_serie_35) |
| Plone Volto | CMS | react | `volto-silverpoint` | [36](/blog/silverpoint_serie_36) |
| Plone Classic UI | CMS | python | `collective.silverpoint` | [36](/blog/silverpoint_serie_36) |
| Power BI | BI | embed | `silverpoint-powerbi` | [37](/blog/silverpoint_serie_37) |
| Tableau | BI | embed | `silverpoint-tableau` | [38](/blog/silverpoint_serie_38) |

La columna «A través de» dice qué dibuja en cada caso: `embed` es este paquete directamente, `python` es el paquete de Python (que incluye el archivo autónomo de `@silverpoint/embed` de su misma versión) y `react` es el adaptador de React con la función `specFromTable`.

## Comprobar que un host dibuja bien

Cada integración pasa el kit de conformidad contra el archivo que distribuye y en el entorno donde lo ejecuta: un caso por gráfico más los ejes de apariencia en cuatro gráficos, con un SHA-256 por dibujo.

```ts
import { conformance } from '@silverpoint/embed/conformance';
import { renderToSVG } from '@silverpoint/embed';

const { passed, failed } = await conformance((spec) => {
  const result = renderToSVG(spec);
  return result.ok ? result.value.svg : '';
});
```

## Embed y los asistentes de IA

El servidor MCP escribe la página por ti: `generate_code` con `framework: "html"` devuelve la etiqueta `<script>` con su `integrity` y un `<silverpoint-chart>`. `search_catalog` encuentra las integraciones, y la habilidad `silverpoint` incluye `references/hosts.md`.

```json
{ "name": "generate_code",
  "arguments": { "target": { "chart": "donut-chart" }, "framework": "html" } }
```

## La presentación

Si prefieres un recorrido visual, el sitio de la documentación tiene [una presentación de silverpoint](https://silverpointweb.vercel.app/presentation) escrita en Markdown con la sintaxis de Marp y dibujada por el propio componente de presentaciones de la librería, `sp_deck`, con gráficos vivos. Sus capítulos: qué es silverpoint, React, Vue y Angular, Reflex, los 60 gráficos y 38 componentes, las presentaciones, el servidor MCP y las habilidades, y el motor de embed con sus hosts. El Markdown se puede descargar desde la misma página.

## Para seguir

* La guía oficial: [Embed in any page](https://silverpointweb.vercel.app/docs/embed), con una demostración en vivo.
* El paquete en npm: [@silverpoint/embed](https://www.npmjs.com/package/@silverpoint/embed).
* El siguiente artículo, el [31](/blog/silverpoint_serie_31), lleva todo esto a Python: DataFrames, Jupyter y Databricks.
