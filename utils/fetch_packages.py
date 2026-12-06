"""Collect the published packages for the Portfolio page's "Packages" section.

    uv run python utils/fetch_packages.py

Writes `web/data/packages.json`: every package of the PyPI user `seraph13` (PyPI's XML-RPC
`user_packages`, then the JSON API per package), every npm package maintained by `ecrespo`
(the registry's search, which covers the `@silverpoint` organisation), and the packages that are
distributed only as GitHub release assets (`GITHUB_PACKAGES`, read with the GitHub CLI `gh`).
The page reads the file at import time, like the Dev Dashboard data: no registry is called at
render time. Spanish summaries live in `web/packages_data.py`.
"""

from __future__ import annotations

import json
import re
import subprocess  # nosec B404
import urllib.request
import xmlrpc.client  # nosec B411
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from typing import cast

OUT = Path(__file__).resolve().parents[1] / "web" / "data" / "packages.json"
PYPI_USER = "seraph13"
NPM_MAINTAINER = "ecrespo"
USER_AGENT = "reflex-resume-packages/1.0"

# Packages that ship as GitHub release assets and are on no registry: repository → what ships.
GITHUB_PACKAGES = {
    "ecrespo/silverpoint-powerbi": "Power BI custom visual (.pbiviz)",
    "ecrespo/silverpoint-tableau": "Tableau viz extensions (.trex)",
    "ecrespo/silverpoint-knime": "KNIME extension (update site)",
    "ecrespo/skills": "Agent Skills (.skill)",
}

# Fallback GitHub repository URLs for registry packages whose metadata omits project_urls.
REPOSITORY_OVERRIDES = {
    "framedown": "https://github.com/ecrespo/framedown",
    "framedown-kokoro": "https://github.com/ecrespo/framedown",
}

GITHUB_REPO = re.compile(r"github\.com[/:]([\w.-]+)/([\w.-]+?)(?:\.git)?(?:[/#?].*)?$", re.I)


def get_json(url: str) -> dict:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})  # noqa: S310
    with urllib.request.urlopen(request, timeout=30) as response:  # nosec B310  # noqa: S310
        return json.load(response)


def github_url(*candidates: str | None) -> str | None:
    """The first candidate that is a GitHub repository, as https://github.com/owner/name."""
    for candidate in candidates:
        if candidate and (m := GITHUB_REPO.search(candidate)):
            return f"https://github.com/{m[1]}/{m[2]}"
    return None


def pypi_package(name: str) -> dict:
    data = get_json(f"https://pypi.org/pypi/{name}/json")
    info = data["info"]
    uploads = sorted(
        min(f["upload_time_iso_8601"] for f in files)
        for files in data["releases"].values()
        if files
    )
    urls = info.get("project_urls") or {}
    repo = github_url(*urls.values(), info.get("home_page")) or REPOSITORY_OVERRIDES.get(
        info["name"]
    )
    homepage = next(
        (
            u
            for k, u in urls.items()
            if k.lower() in ("homepage", "documentation", "docs") and u != repo
        ),
        None,
    )
    return {
        "name": info["name"],
        "registry": "pypi",
        "version": info["version"],
        "summary": (info.get("summary") or "").strip(),
        "released": uploads[-1][:10] if uploads else None,
        "first_released": uploads[0][:10] if uploads else None,
        "releases": len(uploads),
        "url": f"https://pypi.org/project/{info['name']}/",
        "repository": repo,
        "homepage": homepage,
    }


def pypi_packages() -> list[dict]:
    client = xmlrpc.client.ServerProxy("https://pypi.org/pypi")  # nosec B310
    rows = cast(list[list[str]], client.user_packages(PYPI_USER))  # [role, package]
    names = sorted({row[1] for row in rows})
    with ThreadPoolExecutor(8) as pool:
        return list(pool.map(pypi_package, names))


def npm_package(name: str) -> dict:
    data = get_json(f"https://registry.npmjs.org/{name.replace('/', '%2F')}")
    latest = data["dist-tags"]["latest"]
    times = {v: t for v, t in data["time"].items() if v in data["versions"]}
    repository = data.get("repository") or {}
    repo_url = repository.get("url") if isinstance(repository, dict) else repository
    repo = github_url(repo_url, data.get("homepage"))
    homepage = data.get("homepage")
    return {
        "name": name,
        "registry": "npm",
        "version": latest,
        "summary": (data.get("description") or "").strip(),
        "released": times[latest][:10],
        "first_released": min(times.values())[:10],
        "releases": len(times),
        "url": f"https://www.npmjs.com/package/{name}",
        "repository": repo,
        "homepage": None if not homepage or github_url(homepage) else homepage,
    }


def npm_packages() -> list[dict]:
    found = get_json(
        f"https://registry.npmjs.org/-/v1/search?text=maintainer:{NPM_MAINTAINER}&size=250"
    )
    names = sorted(o["package"]["name"] for o in found["objects"])
    with ThreadPoolExecutor(8) as pool:
        return list(pool.map(npm_package, names))


def gh(*args: str) -> dict:
    out = subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout  # nosec B603 B607
    return json.loads(out)


def github_package(repo: str, kind: str) -> dict:
    meta = gh("api", f"repos/{repo}")
    releases = gh("api", f"repos/{repo}/releases?per_page=100")
    latest = gh("api", f"repos/{repo}/releases/latest")
    dates = sorted(r["published_at"] for r in releases if r.get("published_at"))
    return {
        "name": meta["name"],
        "registry": "github",
        "version": latest["tag_name"].removeprefix("v"),
        "summary": (meta.get("description") or "").strip(),
        "released": latest["published_at"][:10],
        "first_released": dates[0][:10],
        "releases": len(dates),
        "url": latest["html_url"],
        "repository": meta["html_url"],
        "homepage": meta.get("homepage") or None,
        "kind": kind,
        "assets": len(latest.get("assets", [])),
    }


def main() -> None:
    packages = pypi_packages() + npm_packages()
    packages += [github_package(repo, kind) for repo, kind in GITHUB_PACKAGES.items()]
    OUT.write_text(
        json.dumps(
            {"as_of": date.today().isoformat(), "packages": packages}, ensure_ascii=False, indent=1
        )
        + "\n"
    )
    counts = {r: sum(p["registry"] == r for p in packages) for r in ("pypi", "npm", "github")}
    print(f"{len(packages)} packages {counts} -> {OUT}")


if __name__ == "__main__":
    main()
