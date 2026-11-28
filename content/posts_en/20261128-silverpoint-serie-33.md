Title: Silverpoint, article 33: silverpoint in KNIME
Date: 2026-11-28 10:45
Category: Tutorial Silverpoint
Tags: silverpoint, embed, knime, python, Visualización
lang: en
translation: true
Slug: silverpoint_serie_33
Authors: Ernesto Crespo
Summary: The silverpoint-knime extension adds 56 view nodes to KNIME Analytics Platform, one per chart, that draw from a table. Each node shows an accessible HTML view and, with Node.js, writes the chart as SVG on an image port.

[KNIME Analytics Platform](https://www.knime.com/) builds data workflows by dragging nodes onto a canvas, without writing code. The [silverpoint-knime](https://github.com/ecrespo/silverpoint-knime) extension adds one view node per chart a table can feed, 56 in all, under *Community › Silverpoint* and grouped by family.

Each node shows a self-contained, accessible HTML view: keyboard reading, a readout with the active value and a table as an alternative. If you also have Node.js, the node writes the chart as SVG on an image port, ready for a report.

It draws with the `silverpoint` Python package, version 0.11.0.post1, which uses engine 0.11.0 (we saw the package in [article 31](/blog/silverpoint_serie_31)).

![The hits-per-hour chart the Silverpoint Line chart node draws, on silverpoint paper and on cyanotype](./images/silverpoint-host-knime.png)

## Requirements

| Requirement | |
|---|---|
| KNIME Analytics Platform | 5.9 or later |
| Node.js | 20 or later, optional: only for the SVG image port |
| Network | None at execution: the chart's script travels inside the view |

## Install

1. Download `silverpoint-knime-<version>-update-site.zip` from the repository's [releases](https://github.com/ecrespo/silverpoint-knime/releases).
2. In KNIME: *File › Preferences › Install/Update › Available Software Sites › Add… › Archive…* and pick the zip.
3. *File › Install KNIME Extensions…*, search for *silverpoint*, install it and restart.

The first use creates the extension's Python environment. It works offline: everything needed is inside the zip.

## Using a node

1. Drag *Silverpoint Line chart* (or any other) onto the canvas and connect a table to it.
2. In the dialog, pick a column for each role (*X*, *Value*…). Each list shows only the columns of the type the role asks for, and optional roles accept *none*. Then set the chart's options, the view (title, description, data table) and the appearance (ground, substrate, mode and palette).
3. Execute. The view shows the chart and the image port holds its SVG.

The advanced settings tab has two options:

| Advanced setting | What it does |
|---|---|
| *Row limit* | 10,000 by default. If the table is longer, it draws the first rows and the node warns with both counts |
| *Node.js executable* | Where Node.js is, for the SVG port. If it is not found, the port holds a notice and the node gives a warning |

Any setting can be driven by a flow variable, the ground, the mode and the palette among them. So one workflow can draw the chart on silverpoint for a report and on cyanotype for a slide.

## Example: hits per hour

The repository has a small table, `demo/hits-per-hour.csv`, to try the line, area and step charts on, and a ready workflow, `workflows_examples/silverpoint-example.knwf`, imported with *File › Import KNIME Workflow…*.

```csv
hour,hits,baseline
00,18,22
02,14,18
04,11,15
06,16,17
08,34,30
10,58,48
12,71,60
```

The steps:

1. *CSV Reader* on `hits-per-hour.csv`.
2. *Silverpoint Line chart*: *X* `hour`, *Value* `hits`, *Secondary* `baseline` (the dotted series) and *Title* `Hits per hour`.
3. Open the node's view to read the chart by keyboard. To save the SVG for a report, connect the image port to *Image Writer (Port)*.
4. To switch the paper from a variable: a *Variable Creator* with `ground` = `cyanotype`, bound to *Ground* in the node's *Flow Variables* tab.

The image above shows what steps 2 and 4 draw with the same engine: the same table, first on the default ground and then with `ground` = `cyanotype`.

## Why a view node and not an image

KNIME already has chart nodes. What this one adds is that the view is not a flat image: the chart reads by keyboard, switches to `precision` mode under high contrast and carries its data table as an alternative for screen readers. And since the script travels inside the view, the workflow works the same on a machine with no connection.

## Next

* The official guide: [silverpoint in KNIME](https://silverpointweb.vercel.app/docs/hosts/knime).
* The repository: [ecrespo/silverpoint-knime](https://github.com/ecrespo/silverpoint-knime).
* The next article, [34](/blog/silverpoint_serie_34), moves to another workflow tool: n8n, with a video of the workflow built from scratch.
