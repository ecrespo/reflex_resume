Title: Silverpoint, artículo 35: silverpoint en Apache Superset
Date: 2026-11-28 11:15
Category: Tutorial Silverpoint
Tags: silverpoint, embed, superset, react, BI, Visualización
lang: es
translation: true
Slug: silverpoint_serie_35
Authors: Ernesto Crespo
Summary: superset-plugin-chart-silverpoint añade 56 tipos de visualización a Apache Superset, uno por gráfico, cada uno con un panel de control generado a partir del catálogo de hosts. Superset hace la consulta y silverpoint dibuja con el adaptador de React.

[Apache Superset](https://superset.apache.org/) es una plataforma de BI de código abierto: se conecta a la base de datos, hace la consulta y la muestra en un gráfico o en un panel. El paquete [superset-plugin-chart-silverpoint](https://github.com/ecrespo/superset-plugin-chart-silverpoint) añade 56 tipos de visualización a su galería, uno por cada gráfico que se alimenta con una tabla: *Silverpoint Bar chart*, *Silverpoint Sankey chart*, etc.

El reparto de trabajo es claro. Superset consulta, agrega, filtra y ordena; silverpoint dibuja, con `@silverpoint/react` 0.11.1 y la función `specFromTable` de `@silverpoint/embed` 0.11.1, que vimos en el [artículo 30](/blog/silverpoint_serie_30).

![Gráfico de barras tramadas de la suma de victorias por equipo, ordenado de mayor a menor, como lo dibuja Silverpoint Bar chart en Superset](./images/silverpoint-host-superset.png)

## Requisitos

| Requisito | |
|---|---|
| Superset | La rama `master` (React 18.3), es decir, la versión posterior a la 6.1. Las versiones 6.0 y 6.1 traen React 17 y no son compatibles |
| Dependencias *peer* | `@superset-ui/core`, `@superset-ui/chart-controls`, `react` y `react-dom` ^18.3.0 |

## Instalar el *plugin*

Desde el frontend de Superset:

```shell
cd superset-frontend
npm install superset-plugin-chart-silverpoint
```

Registra el *preset* junto a los de Superset:

```ts
// src/visualizations/presets/MainPreset.ts (MainPreset.js before Superset master)
import { SilverpointChartPreset } from 'superset-plugin-chart-silverpoint';

export default class MainPreset extends Preset {
  constructor() {
    super({
      name: 'Legacy charts',
      presets: [
        new SilverpointChartPreset(),
        // or a subset:
        // new SilverpointChartPreset({ charts: ['bar-chart', 'line-chart', 'sankey-chart'] }),
      ],
      plugins: [ /* … Superset's own … */ ],
    });
  }
}
```

Y reconstruye el frontend:

```shell
npm run build
# Superset master's .npmrc sets min-release-age=3: for three days after a silverpoint
# release npm answers ETARGET for @silverpoint/*. Wait, or:
npm install superset-plugin-chart-silverpoint --min-release-age=0
# in the image: docker build --build-arg NPM_MIN_RELEASE_AGE=0 …
```

Ojo con el comentario del bloque anterior: el `.npmrc` de la rama `master` de Superset pide que un paquete tenga al menos tres días de publicado. Durante esos tres días tras una versión de silverpoint, npm responde `ETARGET` para `@silverpoint/*`. O esperas, o instalas con `--min-release-age=0`.

El paquete importa por su cuenta la hoja de estilos de la librería y EB Garamond, cada gráfico tiene una miniatura clara y otra oscura, y no hace falta tocar la configuración de webpack de Superset. Si prefieres no compilar a mano, el repositorio trae `docker/Dockerfile`, que construye una imagen de Superset con los *plugins* registrados, y `docker/compose.yml`, que la arranca con los ejemplos cargados.

## Cada gráfico

| Panel | Qué contiene |
|---|---|
| *Query* | Un control por rol: un rol `dimension` recibe una columna, un rol `measure` recibe una métrica y un rol `temporal` añade una granularidad de tiempo. Más los filtros, el límite de filas y el orden |
| *Options* | Las opciones propias del gráfico (curva, orientación…) y el título |
| *Appearance* | Estilo base, sustrato, modo y paleta. *Theme default* sigue el tema claro u oscuro de Superset |

Los paneles no se escribieron a mano: se generan a partir del catálogo de hosts, así que cada gráfico pide exactamente los roles y las opciones que tiene.

## Ejemplo: victorias por equipo

Para un gráfico de barras con las victorias de cada equipo:

1. Elige *Silverpoint Bar chart* en la galería.
2. En *X*, la columna `team`.
3. En *Value*, la métrica `SUM(wins)`.
4. Ordena por la métrica, de forma descendente.

Superset agrega, filtra y ordena; el *plugin* une el resultado con `specFromTable` y lo dibuja.

Tres cosas que conviene saber:

* Si falta una columna o una métrica, Superset muestra su error de gráfico con el motivo.
* Con colores forzados o con *aumentar contraste* del sistema, todos los gráficos se dibujan en modo `precision`, diga lo que diga el panel.
* Todavía no emite filtros cruzados (*cross-filters*).

## ¿Por qué no un .supx?

Superset tiene un nuevo sistema de extensiones (archivos `.supx`), pero una extensión no puede aportar un tipo de gráfico: solo ve `@apache-superset/core`, que no tiene registro de gráficos. Por eso el *plugin* clásico es, por ahora, el único camino.

## Para seguir

* La guía oficial: [silverpoint in Apache Superset](https://silverpointweb.vercel.app/docs/hosts/superset).
* El repositorio: [ecrespo/superset-plugin-chart-silverpoint](https://github.com/ecrespo/superset-plugin-chart-silverpoint).
* El siguiente artículo, el [36](/blog/silverpoint_serie_36), lleva los gráficos a un gestor de contenidos: Plone, con Volto y con Classic UI.
