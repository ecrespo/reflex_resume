---
paginate: true
footer: Presentaciones vivas con Silverpoint · Ernesto Crespo
---

<!-- _class: lead -->

# Presentaciones en Markdown con Silverpoint

Diapositivas Marp interactivas con gráficos vivos hidratados, notas del presentador y navegación por teclado dentro de Reflex.

---

## Ritmo de ingeniería 2026 (gráfico vivo)

```silverpoint
{
  "chart": "line-chart",
  "data": [
    {"month": "Ene", "commits": 148},
    {"month": "Feb", "commits": 176},
    {"month": "Mar", "commits": 212},
    {"month": "Abr", "commits": 240},
    {"month": "May", "commits": 265},
    {"month": "Jun", "commits": 254},
    {"month": "Jul", "commits": 298},
    {"month": "Ago", "commits": 271},
    {"month": "Sep", "commits": 286},
    {"month": "Oct", "commits": 324},
    {"month": "Nov", "commits": 294},
    {"month": "Dic", "commits": 48}
  ],
  "props": {
    "xKey": "month",
    "valueKey": "commits",
    "title": "Commits escritos a mano durante 2026",
    "unit": "commits"
  },
  "height": 340
}
```

<!-- Cada bloque silverpoint se hidrata como un gráfico interactivo con descripciones emergentes y tabla accesible. -->

---

## ¿Por qué Marp + Silverpoint en Reflex?

- Diapositivas en Markdown plano versionadas limpiamente en Git (`content/presentations/*.md`)
- Navegación nativa por teclado (flechas, `o` vista general, `f` pantalla completa, `n` notas)
- Fragmentos progresivos por lista sin código JavaScript manual
- Gráficos vivos `silverpoint` en lugar de capturas estáticas

<!-- Pulsa `n` o activa Notas del presentador sobre el visor para ver las anotaciones de cada lámina. -->

---

<!-- _ground: cyanotype -->

## Paquetes Open Source publicados (67 en total)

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
    "title": "Paquetes publicados por registro",
    "centerLabel": "paquetes"
  },
  "height": 340
}
```

<!-- La directiva `<!-- _ground: cyanotype -->` cambia el sustrato solo en esta diapositiva. -->
