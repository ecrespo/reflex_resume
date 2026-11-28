"""The Portfolio page's "Packages" section: one card per published package, grouped by registry."""

import reflex as rx
from reflex_silverpoint_react import sp_button, sp_card, sp_tag

from ..i18n import format_iso_day, format_number, pick, t
from ..packages_data import (
    DATA_AS_OF,
    FAMILIES,
    KINDS_ES,
    PACKAGES,
    REGISTRIES,
    count,
    family,
    summary,
)
from .resume_sections import section_heading

_LINK = "text-[#2F6F86] hover:text-[#1F3D36] hover:underline"
_FACT = "text-gray-600 text-sm py-1 border-b border-gray-100"

_REGISTRY_BUTTON = {"pypi": "PyPI", "npm": "npm", "github": "Release"}


def _facts(package: dict, lang: str) -> list[str]:
    released = format_iso_day(package["released"], lang)
    facts = [
        t(
            lang,
            f"Version {package['version']} · {released}",
            f"Versión {package['version']} · {released}",
        )
    ]
    if package.get("kind"):
        facts.append(
            KINDS_ES.get(package["kind"], package["kind"]) if lang == "es" else package["kind"]
        )
    n = package["releases"]
    first = format_iso_day(package["first_released"], lang)
    facts.append(
        t(
            lang,
            f"{format_number(n, lang)} release{'' if n == 1 else 's'} since {first}",
            f"{format_number(n, lang)} versi{'ón' if n == 1 else 'ones'} desde {first}",
        )
    )
    return facts


def _links(package: dict, lang: str) -> list[tuple[str, str]]:
    links = [(_REGISTRY_BUTTON[package["registry"]], package["url"])]
    if package.get("repository"):
        links.append(("GitHub", package["repository"]))
    if package.get("homepage"):
        links.append((t(lang, "Site", "Sitio"), package["homepage"]))
    return links


def _package_card(package: dict, lang: str) -> rx.Component:
    name = package["name"]
    return sp_card(
        rx.el.p(summary(package, lang), class_name="text-gray-700"),
        rx.el.ul(
            *[rx.el.li(fact, class_name=_FACT) for fact in _facts(package, lang)],
            class_name="mt-3",
        ),
        title=name,
        heading_level=4,
        extra=rx.el.div(
            *[
                sp_button(
                    text,
                    href=url,
                    size="sm",
                    label=t(lang, f"{name} on {text}", f"{name} en {text}"),
                )
                for text, url in _links(package, lang)
            ],
            class_name="flex flex-wrap gap-2",
        ),
        footer=rx.el.div(
            sp_tag(pick(FAMILIES[family(package)], lang), tone=1, size="sm"),
            class_name="flex flex-wrap gap-2",
            aria_label=t(lang, "Family", "Familia"),
        ),
        class_name="h-full",
    )


def _group(registry: dict, lang: str) -> rx.Component:
    packages = [p for p in PACKAGES if p["registry"] == registry["id"]]
    return rx.el.div(
        rx.el.h3(
            pick(registry["title"], lang),
            rx.el.span(f" · {len(packages)}", class_name="text-gray-500 font-normal"),
            class_name="text-2xl font-bold text-gray-700 mb-1",
        ),
        rx.el.p(
            rx.el.a(registry["account"], href=registry["url"], class_name=_LINK),
            class_name="text-sm mb-4",
        ),
        rx.el.div(
            *[_package_card(p, lang) for p in packages],
            class_name="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6",
        ),
        id=f"packages-{registry['id']}",
        class_name="mb-10 scroll-mt-24",
    )


def packages_section(lang: str = "en") -> rx.Component:
    """Every package on PyPI and npm, and those shipped only as GitHub release assets."""
    pypi, npm, github = count("pypi"), count("npm"), count("github")
    as_of = format_iso_day(DATA_AS_OF, lang)
    return rx.el.section(
        section_heading(t(lang, "Packages", "Paquetes")),
        rx.el.p(
            t(
                lang,
                f"{len(PACKAGES)} published packages: {pypi} on PyPI, {npm} on npm (the "
                f"@silverpoint organisation among them) and {github} shipped as GitHub release "
                f"assets. Each has its repository on GitHub. As of {as_of}.",
                f"{len(PACKAGES)} paquetes publicados: {pypi} en PyPI, {npm} en npm (entre ellos "
                f"los de la organización @silverpoint) y {github} distribuidos como archivos de "
                f"releases de GitHub. Cada uno tiene su repositorio en GitHub. Al {as_of}.",
            ),
            class_name="text-gray-700 mb-4 max-w-3xl",
        ),
        rx.el.nav(
            *[
                rx.el.a(
                    f"{pick(registry['title'], lang)} ({count(registry['id'])})",
                    href=f"#packages-{registry['id']}",
                    class_name=_LINK,
                )
                for registry in REGISTRIES
            ],
            aria_label=t(lang, "Package registries", "Registros de paquetes"),
            class_name="flex flex-wrap gap-x-5 gap-y-2 text-sm mb-8",
        ),
        *[_group(registry, lang) for registry in REGISTRIES],
        id="packages",
        class_name="mb-12 scroll-mt-24",
    )
