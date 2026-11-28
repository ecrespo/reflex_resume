Title: Silverpoint, artículo 33: silverpoint en KNIME
Date: 2026-11-28 10:45
Category: Tutorial Silverpoint
Tags: silverpoint, embed, knime, python, Visualización
lang: es
translation: true
Slug: silverpoint_serie_33
Authors: Ernesto Crespo
Summary: La extensión silverpoint-knime añade 56 nodos de vista a KNIME Analytics Platform, uno por gráfico, que dibujan a partir de una tabla. Cada nodo muestra una vista HTML accesible y, con Node.js, escribe el gráfico como SVG en un puerto de imagen.

[KNIME Analytics Platform](https://www.knime.com/) construye flujos de datos arrastrando nodos sobre un lienzo, sin escribir código. La extensión [silverpoint-knime](https://github.com/ecrespo/silverpoint-knime) añade un nodo de vista por cada gráfico que se puede alimentar con una tabla, 56 en total, bajo *Community › Silverpoint* y agrupados por familia.

Cada nodo muestra una vista HTML autónoma y accesible: lectura con teclado, una línea de lectura con el valor activo y una tabla como alternativa. Si además tienes Node.js, el nodo escribe el gráfico como SVG en un puerto de imagen, listo para un informe.

Dibuja con el paquete `silverpoint` de Python, versión 0.11.0.post1, que usa el motor 0.11.0 (el paquete lo vimos en el [artículo 31](/blog/silverpoint_serie_31)).

![El gráfico de visitas por hora que dibuja el nodo Silverpoint Line chart, sobre papel silverpoint y sobre cyanotype](./images/silverpoint-host-knime.png)

## Requisitos

| Requisito | |
|---|---|
| KNIME Analytics Platform | 5.9 o superior |
| Node.js | 20 o superior, opcional: solo para el puerto de imagen SVG |
| Red | Ninguna durante la ejecución: el script del gráfico viaja dentro de la vista |

## Instalación

1. Descarga `silverpoint-knime-<version>-update-site.zip` desde las [*releases*](https://github.com/ecrespo/silverpoint-knime/releases) del repositorio.
2. En KNIME: *File › Preferences › Install/Update › Available Software Sites › Add… › Archive…* y elige el zip.
3. *File › Install KNIME Extensions…*, busca *silverpoint*, instálala y reinicia.

El primer uso crea el entorno de Python de la extensión. Funciona sin conexión: todo lo necesario está dentro del zip.

## Usar un nodo

1. Arrastra *Silverpoint Line chart* (o cualquier otro) al lienzo y conéctale una tabla.
2. En el diálogo, elige una columna para cada rol (*X*, *Value*…). Cada lista muestra solo las columnas del tipo que pide el rol, y los roles opcionales aceptan *none*. Después ajusta las opciones del gráfico, la vista (título, descripción, tabla de datos) y la apariencia (estilo base, sustrato, modo y paleta).
3. Ejecuta. La vista muestra el gráfico y el puerto de imagen contiene su SVG.

En la pestaña de ajustes avanzados hay dos opciones:

| Ajuste avanzado | Qué hace |
|---|---|
| *Row limit* | 10.000 por defecto. Si la tabla es más larga, dibuja las primeras filas y el nodo avisa con los dos conteos |
| *Node.js executable* | Dónde está Node.js, para el puerto SVG. Si no lo encuentra, el puerto contiene un aviso y el nodo da una advertencia |

Cualquier ajuste se puede controlar con una variable de flujo, incluidos el estilo base, el modo y la paleta. Así, un mismo flujo puede dibujar el gráfico sobre silverpoint para un informe y sobre cyanotype para una diapositiva.

## Ejemplo: visitas por hora

El repositorio trae una tabla pequeña, `demo/hits-per-hour.csv`, para probar los gráficos de línea, de área y de escalones, y un flujo ya armado, `workflows_examples/silverpoint-example.knwf`, que se importa con *File › Import KNIME Workflow…*.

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

Los pasos:

1. *CSV Reader* sobre `hits-per-hour.csv`.
2. *Silverpoint Line chart*: *X* `hour`, *Value* `hits`, *Secondary* `baseline` (la serie punteada) y *Title* `Hits per hour`.
3. Abre la vista del nodo para leer el gráfico con el teclado. Para guardar el SVG para un informe, conecta el puerto de imagen a *Image Writer (Port)*.
4. Para cambiar el papel desde una variable: un *Variable Creator* con `ground` = `cyanotype`, enlazado a *Ground* en la pestaña *Flow Variables* del nodo.

La imagen de arriba muestra lo que dibujan los pasos 2 y 4 con el mismo motor: la misma tabla, primero con el estilo base por defecto y después con `ground` = `cyanotype`.

## Por qué un nodo de vista y no una imagen

KNIME ya tiene nodos de gráficos. Lo que añade este es que la vista no es una imagen plana: el gráfico se lee con el teclado, cambia a modo `precision` con alto contraste y trae su tabla de datos como alternativa para lectores de pantalla. Y como el script viaja dentro de la vista, el flujo funciona igual en un equipo sin conexión.

## Para seguir

* La guía oficial: [silverpoint in KNIME](https://silverpointweb.vercel.app/docs/hosts/knime).
* El repositorio: [ecrespo/silverpoint-knime](https://github.com/ecrespo/silverpoint-knime).
* El siguiente artículo, el [34](/blog/silverpoint_serie_34), cambia de herramienta de flujos: n8n, con un vídeo del flujo construido desde cero.
