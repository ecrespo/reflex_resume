Title: Silverpoint, article 37: silverpoint in Power BI
Date: 2026-11-28 11:45
Category: Tutorial Silverpoint
Tags: silverpoint, embed, power bi, BI, Visualización
lang: en
translation: true
Slug: silverpoint_serie_37
Authors: Ernesto Crespo
Summary: silverpoint-powerbi is a Power BI custom visual that draws any of 56 charts: you pick the chart in the format pane, drop dimensions on Categories and measures on Values. It is drawn by the silverpoint engine bundled in the visual, with no network requests and no privileges.

[Power BI](https://www.microsoft.com/power-platform/products/power-bi) supports custom visuals, imported from a `.pbiviz` file. [silverpoint-powerbi](https://github.com/ecrespo/silverpoint-powerbi) is a single one that draws any of 56 charts: you pick the chart in the format pane, drop the dimensions on *Categories* and the measures on *Values*.

It is drawn by silverpoint's own engine, `@silverpoint/embed` 0.10.1 in its full build with EB Garamond, bundled in the visual (we saw the engine in [article 30](/blog/silverpoint_serie_30)). The visual makes no network requests and asks for no privileges.

![Two pages of the sample report: sales by region against target as bars, and car models in parallel coordinates](./images/silverpoint-host-powerbi.png)

## Requirements

| Requirement | |
|---|---|
| Power BI | Desktop or the service, with custom visuals from a file allowed |
| Rows | Up to 10,000 per visual; if the query returns more, a notice says how many are drawn |

## Use

1. Download `silverpoint….pbiviz` from the [latest release](https://github.com/ecrespo/silverpoint-powerbi/releases) and import it (*Visualizations → … → Import a visual from a file*).
2. In *Format → Chart → Chart type* you pick the chart; they are grouped by family. The same card shows which field position feeds which role.
3. Drop the fields in that order. While a required role is missing, the visual says which one and in which well.
4. *Chart options*, *View* (title, description, data table) and *Appearance* (ground, substrate, mode and palette; *Default* follows the report theme) complete the format pane.

For example, for a line chart:

| Well position | Role |
|---|---|
| *Categories* 1 | X |
| *Values* 1 | Value |
| *Values* 2 | Secondary (optional) |

## Example: the sample report

The repository's [`samples/`](https://github.com/ecrespo/silverpoint-powerbi/tree/main/samples) folder has three small CSV files and a walkthrough, one page per chart. Power BI sums the measures: keep the default aggregation, *Sum*.

| Page | Chart type | *Categories* | *Values* |
|---|---|---|---|
| *Sales by region* | Bars · Bar chart | `Region` | `Sales`, `Target` |
| *Daily visits* | Lines · Line chart | `Day` (as **Day**, not the date hierarchy) | `Visits`, `Baseline` |
| *Car models* | Hierarchies dimensions · Parallel coordinates chart | `Model` | `Mass`, `Price`, `Power`, `Range` |

On the parallel coordinates, every measure after the first position is one more axis. On *Daily visits*, set *Chart options: Line chart → Curve* to `Monotone`.

The image at the top shows the *Sales by region* and *Car models* pages, drawn by the same engine from the CSV files in `samples/`.

## Reading and selection

The chart reads by keyboard (give it focus and use the arrows) and draws in `precision` mode under high contrast. On a chart with a single dimension, choosing an item (with a click or with Enter) selects its row, so the report's other visuals highlight it; a click on the background clears the selection. The visual ships in English and in Spanish.

## Next

* The official guide: [silverpoint in Power BI](https://silverpointweb.vercel.app/docs/hosts/power-bi).
* The repository: [ecrespo/silverpoint-powerbi](https://github.com/ecrespo/silverpoint-powerbi).
* The next article, [38](/blog/silverpoint_serie_38), closes the tour of the hosts with Tableau.
