Title: Silverpoint, artículo 38: silverpoint en Tableau
Date: 2026-11-28 12:00
Category: Tutorial Silverpoint
Tags: silverpoint, embed, tableau, BI, Visualización
lang: es
translation: true
Slug: silverpoint_serie_38
Authors: Ernesto Crespo
Summary: silverpoint-tableau son extensiones de visualización para Tableau que dibujan en la tarjeta Marks: una extensión por gráfico, 55 en total, cada una con sus propias casillas, dibujadas por el script autónomo de silverpoint servido desde GitHub Pages.

Desde la versión 2024.2, [Tableau](https://www.tableau.com/) admite extensiones de visualización (*viz extensions*): un tipo de marca nuevo en la tarjeta *Marks* que dibuja una página web con los datos de la hoja. [silverpoint-tableau](https://github.com/ecrespo/silverpoint-tableau) trae una extensión por gráfico, 55 en total, cada una con sus propias casillas (*X*, *Value*, *Row*…).

Las dibuja el script autónomo de silverpoint, `silverpoint-embed.full.js` de `@silverpoint/embed` 0.10.1 (lo vimos en el [artículo 30](/blog/silverpoint_serie_30)), servido junto con la página desde GitHub Pages del repositorio.

![Gráfico de líneas de visitas por hora con la línea base punteada, en paleta sepia, como lo dibuja la extensión line-chart](./images/silverpoint-host-tableau.png)

## Requisitos

| Requisito | |
|---|---|
| Tableau | Desktop, Server o Cloud 2024.2 o superior (Extensions API 1.12) |
| Datos | Solo datos de resumen: ningún manifiesto pide los datos completos |
| No disponible | `candlestick-chart`: tiene cinco roles y una extensión de visualización acepta como máximo cuatro casillas |

Por eso son 55 y no 56: las velas japonesas no caben en cuatro casillas.

## Para autores

1. Descarga el `.trex` del gráfico que quieras desde la [última *release*](https://github.com/ecrespo/silverpoint-tableau/releases), o `silverpoint-tableau-trex-X.Y.Z.zip` con todos.
2. En una hoja: *Marks card → mark type → Viz Extensions → Add Extension → Access Local Viz Extensions*, y elige el archivo.
3. Arrastra campos a las casillas de la extensión. Mientras falte alguna obligatoria, el gráfico dice cuáles hay que llenar.
4. *Format Extension* abre las opciones del gráfico, las de la vista (título, tabla de datos) y la apariencia (estilo base, sustrato, modo y paleta). Se guardan con el libro de trabajo.

Por ejemplo, para un gráfico de líneas de visitas por hora: `line-chart.trex`, `Hour` en *X*, `SUM(Hits)` en *Value* y, para la serie punteada, `SUM(Baseline)` en *Secondary*. El gráfico ocupa toda la hoja, se lee con el teclado, pasa a modo `precision` con alto contraste y, si hay una sola casilla de dimensión, selecciona las marcas correspondientes cuando pulsas Enter sobre un elemento.

El manifiesto declara una casilla por rol y la página que dibuja:

```xml
<manifest manifest-version="0.1" xmlns="http://www.tableau.com/xml/extension_manifest">
  <worksheet-extension id="to.seraph.silverpoint.line-chart" extension-version="0.1.0">
    <min-api-version>1.12</min-api-version>
    <source-location>
      <url>https://ecrespo.github.io/silverpoint-tableau/v0.1/index.html?chart=line-chart</url>
    </source-location>
    <encoding id="x">
      <display-name>X</display-name>
      <role-spec><role-type>discrete-dimension</role-type></role-spec>
      <fields max-count="1"/>
    </encoding>
    <encoding id="value">
      <display-name>Value</display-name>
      <role-spec><role-type>continuous-measure</role-type><role-type>discrete-measure</role-type></role-spec>
      <fields max-count="1"/>
    </encoding>
    <!-- … secondary … -->
  </worksheet-extension>
</manifest>
```

Los manifiestos no se escriben a mano: cada casilla sale de los roles del catálogo de hosts. Un rol `dimension` acepta una dimensión discreta y un rol `measure`, una medida continua o discreta.

## Para administradores

Las extensiones usan la red, porque la página se carga desde GitHub Pages. En Tableau Server o Tableau Cloud, permite esta URL en *Settings → Extensions → Enable specific extensions*:

```url
https://ecrespo.github.io/silverpoint-tableau/v0.1/index.html
```

Cada línea de versiones tiene su propia carpeta (`/v0.1/`, `/v0.2/`…) que no cambia una vez publicada, así que un libro de trabajo sigue funcionando después de la siguiente versión. La página carga dos scripts, los dos desde ese mismo origen (la librería de la Extensions API de Tableau y el archivo autónomo de silverpoint), y no envía los datos de la hoja a ningún sitio.

## Fin del recorrido por los hosts

Con este artículo terminan los hosts de silverpoint 0.11. En resumen:

| Si trabajas con | Artículo |
|---|---|
| Una página HTML, un servidor Node o tu propio host | [30](/blog/silverpoint_serie_30) |
| Python, Jupyter o Databricks | [31](/blog/silverpoint_serie_31) |
| Flask o Django | [32](/blog/silverpoint_serie_32) |
| KNIME | [33](/blog/silverpoint_serie_33) |
| n8n | [34](/blog/silverpoint_serie_34) |
| Apache Superset | [35](/blog/silverpoint_serie_35) |
| Plone, con Volto o con Classic UI | [36](/blog/silverpoint_serie_36) |
| Power BI | [37](/blog/silverpoint_serie_37) |
| Tableau | Este |

Todos dibujan con el mismo motor, así que un gráfico se ve y se lee igual en un cuaderno de Databricks, en un informe de Power BI o en una página de Plone.

## Para seguir

* La guía oficial: [silverpoint in Tableau](https://silverpointweb.vercel.app/docs/hosts/tableau).
* El repositorio: [ecrespo/silverpoint-tableau](https://github.com/ecrespo/silverpoint-tableau).
* Todas las integraciones, en la [tabla de hosts](https://silverpointweb.vercel.app/docs/embed#hosts) de la documentación.
