"""Build a traceable index of the public NICE CXone Studio documentation."""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import threading
import time
import urllib.parse
import xml.etree.ElementTree as ET
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

import requests


ORIGIN = "https://help.nicecxone.com"
SITEMAP_URL = f"{ORIGIN}/sitemap.xml"
STUDIO_PREFIX = f"{ORIGIN}/content/studio/"
USER_AGENT = "FlowBase Studio documentation indexer/1.0"
THREAD_LOCAL = threading.local()
VOID_TAGS = {
    "area",
    "base",
    "br",
    "col",
    "embed",
    "hr",
    "img",
    "input",
    "link",
    "meta",
    "param",
    "source",
    "track",
    "wbr",
}
SKIP_TAGS = {"script", "style", "svg", "form", "button", "template"}
SPACE_RE = re.compile(r"\s+")
MISSING_TITLES = {
    "page not found",
    "página não encontrada",
    "topic not found",
    "tópico não encontrado",
}


@dataclass(frozen=True)
class SitemapPage:
    english_url: str
    relative_path: str
    last_modified: str
    in_sitemap: bool = True
    discovered_from: tuple[str, ...] = ()

    @property
    def portuguese_url(self) -> str:
        encoded_path = urllib.parse.quote(self.relative_path, safe="/")
        return f"{ORIGIN}/pt-br/content/studio/{encoded_path}"

    @property
    def category(self) -> str:
        parts = self.relative_path.split("/")
        return parts[0] if len(parts) > 1 else "overview"


class StudioPageParser(HTMLParser):
    """Extract compact metadata while reading the complete article body."""

    def __init__(self, page_url: str) -> None:
        super().__init__(convert_charrefs=True)
        self.page_url = page_url
        self.in_main = False
        self.main_div_depth = 0
        self.skip_depth = 0
        self.capture_tag = ""
        self.capture_parts: list[str] = []
        self.title_parts: list[str] = []
        self.in_title = False
        self.headings: list[dict[str, str | int]] = []
        self.text_parts: list[str] = []
        self.links: set[str] = set()
        self.meta_description = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        attr = {key.lower(): value or "" for key, value in attrs}

        if tag == "meta" and attr.get("name", "").lower() == "description":
            self.meta_description = self._clean(attr.get("content", ""))

        if tag == "title":
            self.in_title = True

        if not self.in_main and attr.get("id") == "mc-main-content":
            self.in_main = True
            self.main_div_depth = 1
        elif self.in_main and tag == "div":
            self.main_div_depth += 1

        if not self.in_main:
            return

        classes = set(attr.get("class", "").lower().split())
        if self.skip_depth or tag in SKIP_TAGS or "nocontent" in classes:
            if tag not in VOID_TAGS:
                self.skip_depth += 1
            return

        if tag in {"h1", "h2", "h3", "h4"}:
            self.capture_tag = tag
            self.capture_parts = []
        elif tag == "a" and attr.get("href"):
            target = urllib.parse.urljoin(self.page_url, attr["href"])
            parsed = urllib.parse.urlsplit(target)
            clean_target = urllib.parse.urlunsplit(
                (parsed.scheme, parsed.netloc, parsed.path, parsed.query, "")
            )
            self.links.add(clean_target)

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if self.in_title and tag == "title":
            self.in_title = False

        if self.in_main and self.skip_depth:
            if tag not in VOID_TAGS:
                self.skip_depth -= 1
            if tag == "div":
                self.main_div_depth -= 1
                if self.main_div_depth == 0:
                    self.in_main = False
            return

        if self.in_main and tag == self.capture_tag:
            value = self._clean(" ".join(self.capture_parts))
            if value:
                self.headings.append({"level": int(tag[1]), "text": value})
            self.capture_tag = ""
            self.capture_parts = []

        if self.in_main and tag == "div":
            self.main_div_depth -= 1
            if self.main_div_depth == 0:
                self.in_main = False

    def handle_data(self, data: str) -> None:
        value = self._clean(data)
        if not value:
            return
        if self.in_title:
            self.title_parts.append(value)
        if self.in_main and not self.skip_depth:
            self.text_parts.append(value)
            if self.capture_tag:
                self.capture_parts.append(value)

    @staticmethod
    def _clean(value: str) -> str:
        return SPACE_RE.sub(" ", html.unescape(value)).strip()

    def result(self) -> dict:
        title = ""
        for heading in self.headings:
            if heading["level"] == 1:
                title = str(heading["text"])
                break
        if not title:
            title = self._clean(" ".join(self.title_parts))

        normalized_text = self._clean(" ".join(self.text_parts))
        lower_text = normalized_text.casefold()
        is_missing = any(item in title.casefold() for item in MISSING_TITLES)
        translation_warning = (
            "não reflete as atualizações mais recentes" in lower_text
            or "does not reflect the latest updates" in lower_text
        )
        studio_links = sorted(
            link
            for link in self.links
            if urllib.parse.urlsplit(link).path.casefold().startswith(
                ("/content/studio/", "/pt-br/content/studio/")
            )
        )
        return {
            "title": title,
            "description": self.meta_description,
            "headings": self.headings,
            "word_count": len(normalized_text.split()),
            "content_sha256": hashlib.sha256(
                normalized_text.encode("utf-8")
            ).hexdigest(),
            "translation_warning": translation_warning,
            "is_missing": is_missing,
            "studio_links": studio_links,
        }


def fetch_bytes(url: str, attempts: int = 3) -> tuple[bytes, str, int]:
    session = getattr(THREAD_LOCAL, "session", None)
    if session is None:
        session = requests.Session()
        session.headers.update(
            {
                "User-Agent": USER_AGENT,
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            }
        )
        THREAD_LOCAL.session = session
    last_error: Exception | None = None
    for attempt in range(attempts):
        try:
            response = session.get(url, timeout=(15, 45))
            if response.status_code == 429 or response.status_code >= 500:
                response.raise_for_status()
            return response.content, response.url, response.status_code
        except requests.RequestException as exc:
            last_error = exc
            if attempt + 1 < attempts:
                time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"Falha ao obter {url}: {last_error}")


def decode_html(payload: bytes) -> str:
    prefix = payload[:4096].decode("ascii", errors="ignore")
    match = re.search(r"charset=[\"']?([\w-]+)", prefix, flags=re.IGNORECASE)
    encoding = match.group(1) if match else "utf-8"
    try:
        return payload.decode(encoding, errors="replace")
    except LookupError:
        return payload.decode("utf-8", errors="replace")


def parse_page(url: str) -> dict:
    started = time.perf_counter()
    try:
        payload, final_url, status = fetch_bytes(url)
        document = decode_html(payload)
        parser = StudioPageParser(final_url)
        parser.feed(document)
        result = parser.result()
        folded_document = document.casefold()
        result["translation_warning"] = result["translation_warning"] or (
            "não reflete as atualizações mais recentes" in folded_document
            or "does not reflect the latest updates" in folded_document
        )
        result.update(
            {
                "requested_url": url,
                "final_url": final_url,
                "http_status": status,
                "bytes": len(payload),
                "elapsed_ms": round((time.perf_counter() - started) * 1000),
                "error": "",
            }
        )
        return result
    except Exception as exc:  # Keep the coverage report complete after a network error.
        return {
            "requested_url": url,
            "final_url": "",
            "http_status": 0,
            "bytes": 0,
            "elapsed_ms": round((time.perf_counter() - started) * 1000),
            "error": str(exc),
            "title": "",
            "description": "",
            "headings": [],
            "word_count": 0,
            "content_sha256": "",
            "translation_warning": False,
            "is_missing": True,
            "studio_links": [],
        }


def get_sitemap_inventory() -> tuple[list[SitemapPage], list[dict]]:
    payload, _, _ = fetch_bytes(SITEMAP_URL)
    root = ET.fromstring(payload)
    namespace = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    pages: list[SitemapPage] = []
    assets: list[dict] = []
    for node in root.findall("sm:url", namespace):
        location = node.findtext("sm:loc", default="", namespaces=namespace)
        if not location.startswith(STUDIO_PREFIX):
            continue
        relative_path = location[len(STUDIO_PREFIX) :]
        encoded_location = (
            f"{STUDIO_PREFIX}{urllib.parse.quote(relative_path, safe='/')}"
        )
        last_modified = node.findtext(
            "sm:lastmod", default="", namespaces=namespace
        )
        if location.lower().endswith((".htm", ".html")):
            pages.append(SitemapPage(encoded_location, relative_path, last_modified))
            continue
        suffix = Path(urllib.parse.unquote(relative_path)).suffix.casefold() or "(sem extensão)"
        parts = relative_path.split("/")
        assets.append(
            {
                "path": relative_path,
                "url": encoded_location,
                "category": parts[0] if len(parts) > 1 else "overview",
                "extension": suffix,
                "sitemap_last_modified": last_modified,
            }
        )
    return (
        sorted(pages, key=lambda item: item.relative_path.casefold()),
        sorted(assets, key=lambda item: item["path"].casefold()),
    )


def build_entry(page: SitemapPage) -> dict:
    portuguese = parse_page(page.portuguese_url)
    english = parse_page(page.english_url)
    return {
        "path": page.relative_path,
        "category": page.category,
        "in_sitemap": page.in_sitemap,
        "discovered_from": list(page.discovered_from),
        "sitemap_last_modified": page.last_modified,
        "portuguese": portuguese,
        "english": english,
    }


def studio_path_from_url(url: str) -> str:
    path = urllib.parse.unquote(urllib.parse.urlsplit(url).path)
    marker = "/content/studio/"
    position = path.casefold().find(marker)
    if position == -1:
        return ""
    relative_path = path[position + len(marker) :].strip("/")
    if not relative_path.casefold().endswith((".htm", ".html")):
        return ""
    return relative_path


def discover_linked_pages(
    entries_by_path: dict[str, dict], workers: int, attempted: set[str]
) -> list[SitemapPage]:
    known = {path.casefold() for path in entries_by_path}
    sources: dict[str, set[str]] = {}
    original_paths: dict[str, str] = {}
    for entry in entries_by_path.values():
        for language in ("portuguese", "english"):
            for url in entry[language]["studio_links"]:
                relative_path = studio_path_from_url(url)
                folded = relative_path.casefold()
                if relative_path and folded not in known and folded not in attempted:
                    original_paths.setdefault(folded, relative_path)
                    sources.setdefault(folded, set()).add(entry["path"])
    attempted.update(sources)

    candidates = [
        SitemapPage(
            english_url=f"{STUDIO_PREFIX}{urllib.parse.quote(original_paths[key], safe='/')}",
            relative_path=original_paths[key],
            last_modified="",
            in_sitemap=False,
            discovered_from=tuple(sorted(sources[key])),
        )
        for key in sorted(sources)
    ]
    if not candidates:
        return []

    accepted: list[SitemapPage] = []
    with ThreadPoolExecutor(max_workers=max(1, min(workers, 10))) as executor:
        futures = {executor.submit(build_entry, page): page for page in candidates}
        for future in as_completed(futures):
            page = futures[future]
            entry = future.result()
            english = entry["english"]
            if english["http_status"] == 200 and not english["is_missing"]:
                entries_by_path[page.relative_path] = entry
                accepted.append(page)
    return accepted


def write_json(path: Path, data: object) -> None:
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def markdown_escape(value: str) -> str:
    return (
        value.replace("\\", "\\\\")
        .replace("[", "\\[")
        .replace("]", "\\]")
        .replace("|", "\\|")
        .replace("\n", " ")
        .strip()
    )


def write_topic_map(path: Path, entries: list[dict], collected_at: str) -> None:
    grouped: dict[str, list[dict]] = {}
    for entry in entries:
        grouped.setdefault(entry["category"], []).append(entry)

    lines = [
        "# Mapa da documentação NICE CXone Studio",
        "",
        f"Catálogo gerado em `{collected_at}` a partir do sitemap oficial.",
        "Os títulos em português são usados quando disponíveis; cada item aponta para a",
        "fonte oficial e mantém a referência inglesa mais atualizada no catálogo JSON.",
        "",
        f"**Cobertura:** {len(entries)} páginas HTML.",
        "",
    ]
    for category in sorted(grouped):
        items = grouped[category]
        lines.extend([f"## {category} ({len(items)})", ""])
        for entry in items:
            pt = entry["portuguese"]
            en = entry["english"]
            title = pt["title"] or en["title"] or entry["path"]
            status = " [somente inglês]" if pt["is_missing"] else ""
            lines.append(
                f"- [{markdown_escape(title)}]({pt['requested_url']}){status}"
            )
        lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def write_coverage(
    path: Path, entries: list[dict], assets: list[dict], collected_at: str
) -> None:
    categories = Counter(entry["category"] for entry in entries)
    sitemap_pages = sum(entry.get("in_sitemap", True) for entry in entries)
    pt_ok = sum(
        entry["portuguese"]["http_status"] == 200
        and not entry["portuguese"]["is_missing"]
        for entry in entries
    )
    en_ok = sum(
        entry["english"]["http_status"] == 200
        and not entry["english"]["is_missing"]
        for entry in entries
    )
    warnings = sum(
        entry["portuguese"]["translation_warning"] for entry in entries
    )
    missing_portuguese = [
        entry
        for entry in entries
        if entry["portuguese"]["http_status"] != 200
        or entry["portuguese"]["is_missing"]
    ]
    translation_warnings = [
        entry for entry in entries if entry["portuguese"]["translation_warning"]
    ]
    linked_pages = [entry for entry in entries if not entry.get("in_sitemap", True)]
    errors = [
        entry
        for entry in entries
        if entry["portuguese"]["error"] or entry["english"]["error"]
    ]
    pt_words = sum(entry["portuguese"]["word_count"] for entry in entries)
    en_words = sum(entry["english"]["word_count"] for entry in entries)
    asset_types = Counter(asset["extension"] for asset in assets)

    lines = [
        "# Relatório de cobertura",
        "",
        f"- Coleta concluída em: `{collected_at}`",
        f"- Páginas HTML encontradas no sitemap: **{sitemap_pages}**",
        f"- Páginas adicionais descobertas por links oficiais: **{len(linked_pages)}**",
        f"- Recursos auxiliares inventariados: **{len(assets)}**",
        f"- Páginas em português disponíveis: **{pt_ok}**",
        f"- Páginas em inglês disponíveis: **{en_ok}**",
        f"- Páginas em português com aviso de tradução: **{warnings}**",
        f"- Palavras processadas em português: **{pt_words:,}**".replace(",", "."),
        f"- Palavras processadas em inglês: **{en_words:,}**".replace(",", "."),
        f"- Falhas de coleta: **{len(errors)}**",
        "",
        "## Cobertura por área",
        "",
        "| Área | Páginas |",
        "|---|---:|",
    ]
    lines.extend(
        f"| `{category}` | {count} |"
        for category, count in sorted(
            categories.items(), key=lambda item: (-item[1], item[0])
        )
    )
    lines.extend(["", "## Recursos auxiliares", "", "| Extensão | Arquivos |", "|---|---:|"])
    lines.extend(
        f"| `{extension}` | {count} |"
        for extension, count in sorted(
            asset_types.items(), key=lambda item: (-item[1], item[0])
        )
    )
    lines.extend(["", "## Falhas", ""])
    if errors:
        for entry in errors:
            messages = " / ".join(
                value
                for value in (
                    entry["portuguese"]["error"],
                    entry["english"]["error"],
                )
                if value
            )
            lines.append(f"- `{entry['path']}`: {messages}")
    else:
        lines.append("Nenhuma falha de rede ou análise foi registrada.")
    lines.extend(["", "## Disponibilidade em português", ""])
    if missing_portuguese:
        for entry in missing_portuguese:
            lines.append(
                f"- `{entry['path']}`: usar a página inglesa `{entry['english']['title']}`."
            )
    else:
        lines.append("Todas as páginas catalogadas estão disponíveis em português.")
    lines.extend(["", "## Avisos de tradução", ""])
    if translation_warnings:
        for entry in translation_warnings:
            lines.append(
                f"- `{entry['path']}`: confirmar alterações na versão inglesa."
            )
    else:
        lines.append("Nenhuma página apresentou aviso de tradução.")
    lines.extend(
        [
            "",
            "## Critério",
            "",
            "A cobertura inclui as páginas `.htm` ou `.html` sob",
            "`https://help.nicecxone.com/content/studio/` presentes no sitemap oficial,",
            "mais páginas válidas descobertas recursivamente nos links desses artigos.",
            "Imagens, XML, ZIP e outros arquivos auxiliares foram contabilizados durante a",
            "delimitação, mas não fazem parte do catálogo textual.",
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("documentation/nice_studio"),
    )
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="Ignore a coleta parcial ou o catálogo existente.",
    )
    args = parser.parse_args()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    partial_path = output / "catalog.partial.json"
    catalog_path = output / "catalog.json"

    pages, assets = get_sitemap_inventory()
    cached: dict[str, dict] = {}
    cache_source = partial_path if partial_path.exists() else catalog_path
    if cache_source.exists() and not args.refresh:
        previous = json.loads(cache_source.read_text(encoding="utf-8"))
        cached = {
            entry["path"]: entry
            for entry in previous.get("pages", [])
            if not entry["portuguese"]["error"] and not entry["english"]["error"]
        }
        for entry in cached.values():
            entry.setdefault("in_sitemap", True)
            entry.setdefault("discovered_from", [])

    pending = [page for page in pages if page.relative_path not in cached]
    print(
        f"Sitemap: {len(pages)} páginas; cache: {len(cached)}; pendentes: {len(pending)}",
        flush=True,
    )

    with ThreadPoolExecutor(max_workers=max(1, min(args.workers, 10))) as executor:
        futures = {executor.submit(build_entry, page): page for page in pending}
        for index, future in enumerate(as_completed(futures), start=1):
            page = futures[future]
            try:
                cached[page.relative_path] = future.result()
            except Exception as exc:
                cached[page.relative_path] = {
                    "path": page.relative_path,
                    "category": page.category,
                    "sitemap_last_modified": page.last_modified,
                    "portuguese": parse_page(page.portuguese_url),
                    "english": {
                        **parse_page(page.english_url),
                        "error": f"Falha inesperada: {exc}",
                    },
                }
            if index % 20 == 0 or index == len(pending):
                partial = {
                    "schema_version": 1,
                    "source": SITEMAP_URL,
                    "pages": sorted(cached.values(), key=lambda item: item["path"]),
                }
                write_json(partial_path, partial)
                print(f"Processadas: {index}/{len(pending)}", flush=True)

    attempted_links: set[str] = set()
    while True:
        discovered = discover_linked_pages(cached, args.workers, attempted_links)
        if not discovered:
            break
        print(
            f"Páginas válidas descobertas por links: +{len(discovered)}",
            flush=True,
        )

    collected_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    entries = sorted(cached.values(), key=lambda item: item["path"].casefold())
    catalog = {
        "schema_version": 1,
        "source": SITEMAP_URL,
        "scope": f"{STUDIO_PREFIX}*.htm (sitemap + links internos válidos)",
        "collected_at": collected_at,
        "sitemap_page_count": len(pages),
        "linked_page_count": sum(
            not entry.get("in_sitemap", True) for entry in cached.values()
        ),
        "page_count": len(entries),
        "pages": entries,
    }
    write_json(catalog_path, catalog)
    write_json(
        output / "assets.json",
        {
            "schema_version": 1,
            "source": SITEMAP_URL,
            "collected_at": collected_at,
            "asset_count": len(assets),
            "assets": assets,
        },
    )
    write_topic_map(output / "TOPIC_MAP.md", entries, collected_at)
    write_coverage(output / "COVERAGE.md", entries, assets, collected_at)
    partial_path.unlink(missing_ok=True)
    print(f"Catálogo concluído: {catalog_path}", flush=True)


if __name__ == "__main__":
    main()
