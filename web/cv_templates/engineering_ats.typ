// ATS-friendly single-column engineering CV template (modeled on r/engineeringresumes)
// with subtle verdigris accents matching seraph.to.
// Data is injected via `--input data=<json>` / `sys_inputs={"data": ...}`.

#let data = json(bytes(sys.inputs.at("data")))
#let sections = data.at("sections")
#let headings = data.at("headings")
#let contact = data.at("contact")
#let lang = data.at("lang")

#let ink = rgb("#1F3D36")
#let accent = rgb("#2F6F86")
#let muted = rgb("#4A5D57")
#let rule_color = rgb("#8BA39B")
#let tint = rgb("#F3F8F6")

#set document(
  title: contact.at("name") + " — " + data.at("role_label"),
  author: contact.at("name"),
)

#set page(
  paper: "us-letter",
  margin: (top: 0.54in, bottom: 0.5in, left: 0.6in, right: 0.6in),
  footer: context [
    #set text(size: 7.8pt, fill: muted)
    #grid(
      columns: (1fr, auto),
      align: (left, right),
      [#contact.at("name") · #link(contact.at("website"))[seraph.to] · #if lang == "es" [Datos al ] else [Data as of ] #data.at("as_of_formatted")],
      [#counter(page).display("1 / 1", both: true)],
    )
  ],
)

#set text(
  font: "Libertinus Serif",
  size: 9.6pt,
  fill: rgb("#1B1F1E"),
  lang: lang,
)

#set par(leading: 0.58em, justify: false)
#show link: set text(fill: accent)

#let section_header(title) = {
  v(0.7em, weak: true)
  block(breakable: false, sticky: true, above: 0.55em, below: 0.42em)[
    #text(size: 10.2pt, weight: "bold", fill: ink, tracking: 0.04em)[#upper(title)]
    #v(-0.55em)
    #line(length: 100%, stroke: 0.65pt + rule_color)
  ]
}

// ---------------------------------------------------------------------------
// Header
// ---------------------------------------------------------------------------

#align(center)[
  #text(size: 18pt, weight: "bold", fill: ink)[#contact.at("name")]
  #v(-0.45em)
  #text(size: 10.5pt, style: "italic", fill: accent)[#data.at("role_label")]
  #v(-0.25em)
  #set text(size: 8.5pt, fill: muted)
  #let contact_parts = (
    contact.at("location") + " · " + contact.at("work_mode"),
    if contact.at("phone") != none { contact.at("phone") },
    link("mailto:" + contact.at("email"))[#contact.at("email")],
    link(contact.at("website"))[seraph.to],
    link(contact.at("github"))[github.com/ecrespo],
    link(contact.at("linkedin"))[linkedin.com/in/ernestocrespo],
  ).filter(x => x != none)
  #contact_parts.join("  |  ")
]

// ---------------------------------------------------------------------------
// Professional Summary
// ---------------------------------------------------------------------------

#if "summary" in sections [
  #section_header(headings.at("summary"))
  #data.at("summary")
]

// ---------------------------------------------------------------------------
// Engineering Evidence Strip
// ---------------------------------------------------------------------------

#if "evidence" in sections [
  #v(0.35em)
  #block(
    width: 100%,
    fill: tint,
    inset: (x: 8pt, y: 5pt),
    radius: 2pt,
    stroke: 0.4pt + rule_color,
  )[
    #grid(
      columns: (auto, auto, auto, 1fr),
      column-gutter: 14pt,
      ..data.at("evidence_strip").map(item => [
        #text(size: 7.5pt, fill: muted)[#upper(item.at("label"))]\
        #text(size: 9pt, weight: "bold", fill: ink)[#item.at("value")]
      ])
    )
  ]
]

// ---------------------------------------------------------------------------
// Technical Skills
// ---------------------------------------------------------------------------

#if "skills" in sections [
  #section_header(headings.at("skills"))
  #for row in data.at("skills") [
    #block(above: 0.15em, below: 0.18em)[
      *#row.at("category"):* #row.at("items")
    ]
  ]
  #if data.at("active_stack").len() > 0 [
    #block(above: 0.25em, below: 0.1em)[
      #text(size: 8.4pt, fill: muted)[
        *#if lang == "es" [Stack más activo (últimos 12 meses):] else [Most active stack (past 12 months):]* #data.at("active_stack").join(", ")
      ]
    ]
  ]
]

// ---------------------------------------------------------------------------
// Professional Experience
// ---------------------------------------------------------------------------

#if "experience" in sections [
  #section_header(headings.at("experience"))
  #for exp in data.at("experience") [
    #block(breakable: false, above: 0.35em, below: 0.35em)[
      #grid(
        columns: (1fr, auto),
        align: (left, right),
        [*#exp.at("title")* — #exp.at("company")],
        text(size: 8.5pt, fill: muted)[#exp.at("period")],
      )
      #if exp.at("responsibilities").len() > 0 [
        #v(-0.25em)
        #list(
          indent: 0.5em,
          body-indent: 0.45em,
          spacing: 0.28em,
          ..exp.at("responsibilities").map(b => [#b])
        )
      ]
      #if exp.at("tech_stack") != "" [
        #v(-0.15em)
        #text(size: 8.2pt, fill: muted)[*Stack:* #exp.at("tech_stack")]
      ]
    ]
  ]
  #block(above: 0.25em, below: 0.15em)[
    #text(size: 8.4pt, style: "italic", fill: muted)[#data.at("early_experience_note")]
  ]
]

// ---------------------------------------------------------------------------
// Selected Projects & Open Source
// ---------------------------------------------------------------------------

#if "projects" in sections [
  #section_header(headings.at("projects"))
  #for proj in data.at("projects") [
    #block(breakable: false, above: 0.28em, below: 0.28em)[
      #grid(
        columns: (1fr, auto),
        align: (left, right),
        [
          *#link(proj.at("url"))[#proj.at("name")]*
          #h(4pt)
          #text(size: 8.2pt, fill: muted)[(#proj.at("tags").join(", "))]
        ],
        text(size: 8.2pt, fill: muted)[#proj.at("metrics")],
      )
      #v(-0.25em)
      #proj.at("description")
    ]
  ]
]

// ---------------------------------------------------------------------------
// Published Packages
// ---------------------------------------------------------------------------

#if "packages" in sections [
  #let pkgs = data.at("packages_summary")
  #section_header(
    headings.at("packages")
      + " ("
      + str(pkgs.at("total"))
      + ": "
      + str(pkgs.at("pypi"))
      + " PyPI · "
      + str(pkgs.at("npm"))
      + " npm · "
      + str(pkgs.at("github"))
      + " GitHub)"
  )
  #list(
    indent: 0.5em,
    body-indent: 0.45em,
    spacing: 0.22em,
    ..pkgs.at("items").map(p => [
      *#link(p.at("url"))[#p.at("name")]* #text(size: 8.2pt, fill: muted)[(#p.at("registry") v#p.at("version"))]: #p.at("summary")
    ])
  )
]

// ---------------------------------------------------------------------------
// Selected Certifications
// ---------------------------------------------------------------------------

#if "certifications" in sections [
  #section_header(headings.at("certifications"))
  #list(
    indent: 0.5em,
    body-indent: 0.45em,
    spacing: 0.2em,
    ..data.at("certifications").map(c => {
      let ym = str(c.at("year")) + "-" + if c.at("month") < 10 { "0" + str(c.at("month")) } else { str(c.at("month")) }
      [
        #text(size: 8.4pt, fill: muted)[#ym] #h(4pt) *#c.at("headline")*
      ]
    })
  )
]

// ---------------------------------------------------------------------------
// Selected Technical Writing (optional section)
// ---------------------------------------------------------------------------

#if "publications" in sections and data.at("publications").len() > 0 [
  #section_header(headings.at("publications"))
  #list(
    indent: 0.5em,
    body-indent: 0.45em,
    spacing: 0.2em,
    ..data.at("publications").map(pub => [
      #text(size: 8.4pt, fill: muted)[#pub.at("date")] #h(4pt) #link(pub.at("url"))[#pub.at("title")] #text(size: 8.2pt, fill: muted)[(#pub.at("category"))]
    ])
  )
]

// ---------------------------------------------------------------------------
// Education & Languages
// ---------------------------------------------------------------------------

#if "education" in sections [
  #let edu = data.at("education")
  #section_header(headings.at("education"))
  #grid(
    columns: (1fr, auto),
    align: (left, right),
    [*#edu.at("degree")* — #edu.at("university")],
    text(size: 8.5pt, fill: muted)[#edu.at("year")],
  )
  #v(-0.15em)
  #let lang_str = contact.at("languages").map(l => l.at("name") + " (" + l.at("level") + ")").join(" · ")
  #text(size: 8.6pt, fill: muted)[
    *#if lang == "es" [Idiomas:] else [Languages:]* #lang_str #h(10pt)
    *#if lang == "es" [Metodologías:] else [Practices:]* #contact.at("methodologies").join(", ")
  ]
]
