Title: Silverpoint, artículo 36: silverpoint en Plone, con Volto y con Classic UI
Date: 2026-11-28 11:30
Category: Tutorial Silverpoint
Tags: silverpoint, embed, plone, volto, python, react, CMS, Visualización
lang: es
translation: true
Slug: silverpoint_serie_36
Authors: Ernesto Crespo
Summary: Dos complementos para Plone, uno por cada interfaz. volto-silverpoint es un bloque de Volto que dibuja un gráfico a partir de una tabla, renderizado en el servidor e hidratado. collective.silverpoint es un tipo de contenido Chart con una vista para Classic UI y una vista de navegador para plantillas.

[Plone](https://plone.org/) es un gestor de contenidos de código abierto escrito en Python, con dos interfaces: Volto, en React, y Classic UI, con plantillas del lado del servidor. silverpoint tiene un complemento para cada una:

* [volto-silverpoint](https://github.com/ecrespo/volto-silverpoint): un bloque de Volto que dibuja un gráfico a partir de una tabla, renderizado en el servidor e hidratado en el navegador. Dibuja con `@silverpoint/react` y `@silverpoint/embed` 0.11.2.
* [collective.silverpoint](https://github.com/ecrespo/collective.silverpoint): un tipo de contenido *Chart* con una vista para Classic UI y una vista de navegador para usar en plantillas. Dibuja con el paquete `silverpoint` de Python 0.11.0.post1, el del [artículo 31](/blog/silverpoint_serie_31).

Los dos hablan el mismo idioma: la especificación de un *Chart* de Classic UI, tal como la serializa `plone.restapi`, es una que el bloque de Volto puede dibujar.

![Gráfico de barras horizontales de victorias por equipo sobre papel cyanotype, el ejemplo del bloque de Volto](./images/silverpoint-host-plone.png)

## Requisitos

| Requisito | |
|---|---|
| Volto | 18 o 19 (probado en 18.36.0 y 19.8.1); Node 22 o superior y pnpm 10 |
| Backend de Plone | 6.x con `plone.volto` y `plone.restapi`; el bloque de Volto no necesita ningún paquete en el backend |
| Classic UI | Plone 6.0, 6.1 o 6.2 con Python 3.10 a 3.13 |

## Volto: el bloque Silverpoint chart

Instala el complemento y regístralo:

```shell
pnpm add volto-silverpoint
```

```js
// volto.config.js
module.exports = { addons: ['volto-silverpoint'] };
```

Para usarlo:

1. Añade un bloque **Silverpoint chart** (grupo *Common*, permitido en todos los tipos de contenido).
2. Dale una tabla: **pega** CSV (separado por comas, punto y coma o tabuladores) o JSON (`[{"col": value}]` o `{"columns": […], "values": [[…]]}`), **sube** un `.csv` o un `.json`, o elige un **Table file**: un elemento *File* de Plone que se lee cada vez que el bloque se dibuja.
3. Elige el gráfico, une sus roles con las columnas (si solo una columna encaja con un rol, ya viene elegida) y ajusta las opciones, la apariencia y los campos de la vista.

Una tabla para pegar y obtener un gráfico de barras:

```csv
team;wins
A;12
B;9
C;15
```

El bloque guarda JSON plano, nunca marcado ya dibujado, y `plone.restapi` lo devuelve sin cambios:

```json
{
  "@type": "silverpointChart",
  "chart": "bar-chart",
  "table": { "columns": ["team", "wins"], "rows": [{ "team": "A", "wins": 12 }] },
  "role_x": "team",
  "role_value": "wins",
  "opt_orientation": "rows",
  "ground": "cyanotype",
  "title": "Wins per team"
}
```

Las tablas pegadas o subidas se guardan dentro del bloque, hasta 2.000 filas. Una tabla más grande se rechaza y el editor pide un elemento *File*, que se referencia en lugar de copiarse. El editor explica por qué una tabla no encaja con el gráfico; la vista pública solo muestra el título y la descripción.

## Classic UI: el tipo de contenido Chart

Añade el paquete a tu proyecto:

```text
# requirements.txt (or your buildout's eggs)
collective.silverpoint
```

Reinicia y activa **collective.silverpoint** en *Site Setup → Add-ons* (instala también `plone.restapi`). Después añade un **Chart**: el gráfico, los datos (un *Table file* CSV o JSON, o el campo *Table as text*), el *Role mapping* y las *Options* en JSON, y la apariencia.

```text
Chart         Bar chart
Table as text team,wins
              A,12
              B,9
              C,15
Role mapping  {"x": "team", "value": "wins"}
Options       {"orientation": "rows"}
```

Los formularios de alta y de edición validan el gráfico con el paquete `silverpoint` y muestran su mensaje en el campo que falla: una columna desconocida en el *Role mapping*, una opción desconocida en las *Options*. Un *Chart* es contenido como cualquier otro: tiene flujo de publicación, permisos, versiones y aparece en las búsquedas. El panel de control *Silverpoint charts* guarda el estilo base, el sustrato, el modo y la paleta que usa un gráfico cuando no define los suyos.

Para dibujar un gráfico en cualquier plantilla, llama a la vista `@@silverpoint-chart`:

```html
<!-- a Chart item by UID -->
<div tal:replace="structure python: context.restrictedTraverse('@@silverpoint-chart')(uid=chart_uid)" />

<!-- or a spec built in the template -->
<div tal:replace="structure python: context.restrictedTraverse('@@silverpoint-chart')(
       spec={'chart': 'bar-chart', 'data': rows, 'props': {'xKey': 'team', 'valueKey': 'wins'}})" />
```

La vista escribe un `<silverpoint-chart shadow>` con la especificación y, dentro, el título, la descripción y los datos como tabla HTML. Eso es lo que recibe un lector sin JavaScript y lo que indexa un buscador. El sitio sirve el script en `@@silverpoint-script.js?v=<version>`, con su `integrity` y solo en las páginas que tienen un gráfico, y el marcado no lleva script en línea, así que funciona con la política de seguridad de contenido (CSP) que Plone trae por defecto.

## ¿Cuál elijo?

Depende de la interfaz de tu sitio. Con Volto, el bloque: el editor arma el gráfico en la propia página. Con Classic UI, el tipo de contenido: el gráfico es un elemento con su propio flujo de publicación y se puede reutilizar desde cualquier plantilla. Y si un día pasas de Classic UI a Volto, la especificación de tus *Chart*, servida por `plone.restapi`, es una que el bloque sabe dibujar.

## Para seguir

* La guía oficial: [silverpoint in Plone](https://silverpointweb.vercel.app/docs/hosts/plone).
* Los repositorios: [ecrespo/volto-silverpoint](https://github.com/ecrespo/volto-silverpoint) y [ecrespo/collective.silverpoint](https://github.com/ecrespo/collective.silverpoint).
* El siguiente artículo, el [37](/blog/silverpoint_serie_37), vuelve al BI con Power BI.
