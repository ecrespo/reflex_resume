---
paginate: true
footer: Silverpoint Live Decks · Ernesto Crespo
---

<!-- _class: lead -->

# Live Markdown Decks with Silverpoint

Interactive Marp presentations with hydrated charts, presenter notes, and keyboard navigation inside Reflex.

---

## 2026 Engineering Cadence (Live Chart)

```silverpoint
{
  "chart": "line-chart",
  "data": [
    {"month": "Jan", "commits": 148},
    {"month": "Feb", "commits": 176},
    {"month": "Mar", "commits": 212},
    {"month": "Apr", "commits": 240},
    {"month": "May", "commits": 265},
    {"month": "Jun", "commits": 254},
    {"month": "Jul", "commits": 298},
    {"month": "Aug", "commits": 271},
    {"month": "Sep", "commits": 286},
    {"month": "Oct", "commits": 324},
    {"month": "Nov", "commits": 294},
    {"month": "Dec", "commits": 48}
  ],
  "props": {
    "xKey": "month",
    "valueKey": "commits",
    "title": "Hand-written commits across 2026",
    "unit": "commits"
  },
  "height": 340
}
```

<!-- Every silverpoint fence hydrates into an interactive chart with tooltips and accessible data tables. -->

---

## Why Marp + Silverpoint in Reflex?

- Plain Markdown decks versioned cleanly in Git (`content/presentations/*.md`)
- Native keyboard navigation (arrows, `o` overview, `f` fullscreen, `n` speaker notes)
- Fragmented bullet reveals without JavaScript boilerplate
- Live `silverpoint` chart fences instead of stale screenshots

<!-- Press `n` or toggle Presenter notes above the stage to inspect slide commentary. -->

---

<!-- _ground: cyanotype -->

## Published Open-Source Packages (67 Total)

```silverpoint
{
  "chart": "donut-chart",
  "data": [
    {"registry": "PyPI", "packages": 50},
    {"registry": "npm", "packages": 13},
    {"registry": "GitHub Releases", "packages": 4}
  ],
  "props": {
    "nameKey": "registry",
    "valueKey": "packages",
    "title": "Published packages by registry",
    "centerLabel": "packages"
  },
  "height": 340
}
```

<!-- Per-slide ground override via `<!-- _ground: cyanotype -->` works out of the box. -->
