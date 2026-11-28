Title: Silverpoint, article 34: silverpoint in n8n
Date: 2026-11-28 11:00
Category: Tutorial Silverpoint
Tags: silverpoint, embed, n8n, automatización, Visualización
lang: en
translation: true
Slug: silverpoint_serie_34
Authors: Ernesto Crespo
Summary: n8n-nodes-silverpoint is a community node for n8n that draws a chart from a workflow's items, as SVG or as HTML, with no credentials and no external services. With a video of the workflow built from an empty canvas.

[n8n](https://n8n.io/) automates workflows by joining nodes: read a database, call an API, send an e-mail. The [n8n-nodes-silverpoint](https://github.com/ecrespo/n8n-nodes-silverpoint) community node adds one more: it turns the items flowing through the workflow into a finished chart, as SVG or as HTML.

It asks for no credentials and calls no service. The chart is drawn inside the node by silverpoint's own engine, `@silverpoint/embed` 0.11.1, bundled in the package (we saw the engine in [article 30](/blog/silverpoint_serie_30)). It also works as a tool for an AI agent: the model passes it the rows and, for each role, a field's name.

## Watch it built

The video builds a workflow from an empty canvas in n8n 2.31: it installs the node, draws six months of sales as an SVG bar chart, sets options from the catalog, draws an area chart as HTML on cyanotype and a donut from a field, explains an error and serves the interactive chart from a webhook. It runs 1 minute 42 seconds and has captions in English and in Spanish.

<video controls preload="metadata" playsinline width="100%" poster="/blog/video/n8n-nodes-silverpoint-demo.jpg">
<source src="/blog/video/n8n-nodes-silverpoint-demo.mp4" type="video/mp4">
<track kind="captions" src="/blog/video/n8n-nodes-silverpoint-demo.en.vtt" srclang="en" label="English" default>
<track kind="captions" src="/blog/video/n8n-nodes-silverpoint-demo.es.vtt" srclang="es" label="Español">
</video>

*Narration: AI-generated voice (Kokoro, run locally). The video is the same one that appears in the documentation's [n8n guide](https://silverpointweb.vercel.app/docs/hosts/n8n).*

The video's data is six items, one per month, with revenue and cost. This is the bar chart that comes out of them, with `revenue` as the value and `cost` as a second series:

![Hatched bar chart of revenue and cost from January to June, as the Silverpoint node draws it](./images/silverpoint-host-n8n.png)

## Requirements and install

You need a self-hosted n8n instance that allows community nodes. No credential is needed.

In n8n: *Settings → Community Nodes → Install*, and the package `n8n-nodes-silverpoint`.

## The node

| Parameter | What it does |
|---|---|
| *Chart* | Any of the 56 charts a table can feed, grouped by family (`Bars: Bar Chart`…) |
| Role fields | One per role of the chosen chart: the name of the field holding it (`team`, `wins`). Some roles take several comma-separated names; expressions are allowed |
| *Options* | The chart's own options (curve, orientation…) and the common ones (title…) |
| *Rows* | *From Items*: each input item's JSON is one row, and one chart comes out for all of them. *From a Field*: an array of rows in a field of each item, and one chart comes out per item |
| *Ground*, *Substrate*, *Appearance*, *Size* | The paper, its tone, ink or `precision` mode, the palette, the width and the height |
| *Output* | *SVG* (a binary property, `image/svg+xml`, and optionally the markup in `svg`), *HTML* (a static page in `html`) or *Interactive HTML* (the page with the script inlined: keyboard, pointer and resizing) |
| *Embed Fonts* | Embeds EB Garamond, so the output looks the same anywhere |

Each output item carries `chart`, `id` and the render's warnings in `diagnostics`. If a role is missing, the field does not exist or the option is unknown, the node stops with a message naming the parameter to fix. With *Continue On Fail*, that message becomes the item's `error` and the workflow keeps going.

## Three workflows

* **A chart in an e-mail.** *Postgres* (one row per team) → *Silverpoint* (Bar chart, `x` = `team`, `value` = `wins`, SVG output, *Embed Fonts* on) → *Send Email* with the binary property `data` attached.
* **A chart into a file.** *HTTP Request* returning `{ "rows": [...] }` → *Silverpoint* (*Rows From a Field* `rows`, Line chart) → *Write Binary File* at `/data/charts/{{ $json.id }}.svg`.
* **An HTML report.** *Google Sheets* → *Silverpoint* (*Interactive HTML* output) → *Respond to Webhook* with `{{ $json.html }}` as `text/html`.

This is how the node looks in a workflow's JSON: a bar chart from items, as SVG with the markup also in `svg`.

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

And one chart per item, from the array at `rows`:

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

The repository has [`examples/local-run.workflow.json`](https://github.com/ecrespo/n8n-nodes-silverpoint/blob/main/examples/local-run.workflow.json) with every output: SVG, HTML, interactive HTML, rows from a field and an error under *Continue On Fail*. Import it with *Workflow → Import from File*.

## The node as an agent's tool

In a workflow with an AI agent, the node can be connected as a tool. The model does not have to write SVG or know silverpoint: it passes the rows and, for each role, the field's name, and gets the finished chart back. The same error messages you see in the editor tell the model which parameter to fix.

## Next

* The official guide: [silverpoint in n8n](https://silverpointweb.vercel.app/docs/hosts/n8n).
* The repository: [ecrespo/n8n-nodes-silverpoint](https://github.com/ecrespo/n8n-nodes-silverpoint), and the package on [npm](https://www.npmjs.com/package/n8n-nodes-silverpoint).
* The next article, [35](/blog/silverpoint_serie_35), moves to BI tools with Apache Superset.
