Title: Silverpoint, artículo 37: silverpoint en Power BI
Date: 2026-11-28 11:45
Category: Tutorial Silverpoint
Tags: silverpoint, embed, power bi, BI, Visualización
lang: es
translation: true
Slug: silverpoint_serie_37
Authors: Ernesto Crespo
Summary: silverpoint-powerbi es un visual personalizado de Power BI que dibuja cualquiera de 56 gráficos: eliges el gráfico en el panel de formato, arrastras dimensiones a Categories y medidas a Values. Lo dibuja el motor de silverpoint incluido en el visual, sin peticiones de red ni privilegios.

[Power BI](https://www.microsoft.com/power-platform/products/power-bi) admite visuales personalizados, que se importan desde un archivo `.pbiviz`. [silverpoint-powerbi](https://github.com/ecrespo/silverpoint-powerbi) es uno solo que dibuja cualquiera de 56 gráficos: eliges el gráfico en el panel de formato, arrastras las dimensiones a *Categories* y las medidas a *Values*.

Lo dibuja el propio motor de silverpoint, `@silverpoint/embed` 0.10.1 en su versión completa con EB Garamond, incluido en el visual (el motor lo vimos en el [artículo 30](/blog/silverpoint_serie_30)). El visual no hace peticiones de red ni pide privilegios.

![Dos páginas del informe de ejemplo: ventas por región frente al objetivo en barras, y modelos de coche en coordenadas paralelas](./images/silverpoint-host-powerbi.png)

## Requisitos

| Requisito | |
|---|---|
| Power BI | Desktop o el servicio, con los visuales personalizados desde archivo permitidos |
| Filas | Hasta 10.000 por visual; si la consulta devuelve más, un aviso dice cuántas se dibujan |

## Uso

1. Descarga `silverpoint….pbiviz` desde la [última *release*](https://github.com/ecrespo/silverpoint-powerbi/releases) e impórtalo (*Visualizations → … → Import a visual from a file*).
2. En *Format → Chart → Chart type* eliges el gráfico; están agrupados por familia. La misma tarjeta indica qué posición de cada campo alimenta qué rol.
3. Arrastra los campos en ese orden. Mientras falte algún rol obligatorio, el visual dice cuál falta y en qué casilla.
4. *Chart options*, *View* (título, descripción, tabla de datos) y *Appearance* (estilo base, sustrato, modo y paleta; *Default* sigue el tema del informe) completan el panel de formato.

Por ejemplo, para un gráfico de líneas:

| Posición en la casilla | Rol |
|---|---|
| *Categories* 1 | X |
| *Values* 1 | Value |
| *Values* 2 | Secondary (opcional) |

## Ejemplo: el informe de muestra

La carpeta [`samples/`](https://github.com/ecrespo/silverpoint-powerbi/tree/main/samples) del repositorio tiene tres archivos CSV pequeños y una guía paso a paso, una página por gráfico. Power BI suma las medidas: deja la agregación por defecto, *Sum*.

| Página | Tipo de gráfico | *Categories* | *Values* |
|---|---|---|---|
| *Sales by region* | Bars · Bar chart | `Region` | `Sales`, `Target` |
| *Daily visits* | Lines · Line chart | `Day` (como **Day**, no la jerarquía de fechas) | `Visits`, `Baseline` |
| *Car models* | Hierarchies dimensions · Parallel coordinates chart | `Model` | `Mass`, `Price`, `Power`, `Range` |

En las coordenadas paralelas, cada medida después de la primera posición es un eje más. En *Daily visits*, pon *Chart options: Line chart → Curve* en `Monotone`.

La imagen del principio son las páginas *Sales by region* y *Car models*, dibujadas por el mismo motor con los CSV de `samples/`.

## Lectura y selección

El gráfico se lee con el teclado (dale el foco y usa las flechas) y se dibuja en modo `precision` con alto contraste. En un gráfico con una sola dimensión, elegir un elemento (con un clic o con Enter) selecciona su fila, de modo que el resto de visuales del informe la resaltan; un clic en el fondo quita la selección. El visual viene en inglés y en español.

## Para seguir

* La guía oficial: [silverpoint in Power BI](https://silverpointweb.vercel.app/docs/hosts/power-bi).
* El repositorio: [ecrespo/silverpoint-powerbi](https://github.com/ecrespo/silverpoint-powerbi).
* El siguiente artículo, el [38](/blog/silverpoint_serie_38), cierra el recorrido por los hosts con Tableau.
