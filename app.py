import os
import re
import unicodedata
from pathlib import Path

from flask import Flask, abort, render_template, request, send_from_directory

from data.actions import ACTION_COMMANDS
from data.genesys import (
    COMPARISON_GLOSSARY,
    GENESYS_BLOCK_GROUPS,
    GENESYS_DOCUMENTS,
    GENESYS_MODULES,
    GENESYS_PALETTE_GROUPS,
    STUDIO_COMPOSER_COMPARISONS,
)
from data.snippets import SNIPPET_COMMANDS
from data.studio import DESKTOP_STUDIO_MODULES, DESKTOP_STUDIO_SOURCES


BASE_DIR = Path(__file__).resolve().parent
GENESYS_DOC_DIR = BASE_DIR / "documentation" / "genesys_composer"
CATEGORY_NAMES = ("Variáveis", "Condicionais", "Loops", "Ações / Actions")
REQUIRED_FIELDS = ("name", "category", "icon", "shortDesc")
MAX_SEARCH_QUERY_LENGTH = 120
VALID_SEARCH_SCOPES = {"todos", "nice", "genesys"}


def _asset_exists(folder, filename):
    return bool(filename) and (BASE_DIR / "static" / folder / filename).is_file()


def build_catalog():
    duplicate_ids = set(SNIPPET_COMMANDS) & set(ACTION_COMMANDS)
    if duplicate_ids:
        raise ValueError(f"IDs de comandos duplicados: {', '.join(sorted(duplicate_ids))}")

    commands = SNIPPET_COMMANDS | ACTION_COMMANDS
    categories = {name: [] for name in CATEGORY_NAMES}

    for command_id, source in commands.items():
        missing_fields = [field for field in REQUIRED_FIELDS if not source.get(field)]
        if missing_fields:
            raise ValueError(
                f"Comando '{command_id}' sem campos obrigatórios: {', '.join(missing_fields)}"
            )
        if source["category"] not in categories:
            raise ValueError(
                f"Categoria inválida em '{command_id}': {source['category']}"
            )

        command = dict(source)
        command["icon_is_asset"] = _asset_exists("images", command["icon"])
        command["image_available"] = _asset_exists(
            "images", command.get("image_example")
        )
        command["audio_available"] = _asset_exists("audios", command.get("audio"))
        commands[command_id] = command
        categories[command["category"]].append(
            {
                "id": command_id,
                "name": command["name"],
                "icon": command["icon"],
                "icon_is_asset": command["icon_is_asset"],
            }
        )

    return commands, categories


def _build_module_navigation(modules, collection_name):
    module_by_id = {}
    navigation = {}

    for position, module in enumerate(modules):
        module_id = module.get("id")
        if not module_id or not module.get("title") or not module.get("sections"):
            raise ValueError(f"Módulo inválido em {collection_name}: posição {position + 1}")
        if module_id in module_by_id:
            raise ValueError(f"ID de módulo duplicado em {collection_name}: {module_id}")
        module_by_id[module_id] = module

    for position, module in enumerate(modules):
        navigation[module["id"]] = {
            "module": module,
            "previous": modules[position - 1] if position > 0 else None,
            "next": modules[position + 1] if position + 1 < len(modules) else None,
        }

    return module_by_id, navigation


def _flatten_text(value):
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [text for item in value.values() for text in _flatten_text(item)]
    if isinstance(value, (list, tuple, set)):
        return [text for item in value for text in _flatten_text(item)]
    return [str(value)]


def normalize_search_text(value):
    decomposed = unicodedata.normalize("NFKD", str(value))
    without_accents = "".join(
        character for character in decomposed if not unicodedata.combining(character)
    )
    return " ".join(re.findall(r"[a-z0-9]+", without_accents.casefold()))


def _search_record(*, title, description, section, kind, scope, url, content=()):
    searchable = " ".join(
        [title, description, section, kind, scope, *_flatten_text(content)]
    )
    return {
        "title": title,
        "description": description,
        "section": section,
        "kind": kind,
        "scope": scope,
        "url": url,
        "_title_search": normalize_search_text(title),
        "_description_search": normalize_search_text(description),
        "_search_text": normalize_search_text(searchable),
    }


def build_search_records():
    records = []

    for command_id, command in COMMANDS.items():
        records.append(
            _search_record(
                title=command["name"],
                description=command["shortDesc"],
                section=command["category"],
                kind="Comando",
                scope="nice",
                url=f"/comando/{command_id}",
                content=command,
            )
        )

    for module in DESKTOP_STUDIO_MODULES:
        records.append(
            _search_record(
                title=module["title"],
                description=module["summary"],
                section=f"Módulo {module['number']} · Desktop Studio",
                kind="Trilha",
                scope="nice",
                url=f"/nice-studio/modulo/{module['id']}",
                content=module,
            )
        )

    for module in GENESYS_MODULES:
        records.append(
            _search_record(
                title=module["title"],
                description=module["summary"],
                section=f"Módulo {module['number']} · Genesys Composer",
                kind="Trilha",
                scope="genesys",
                url=f"/genesys-composer/modulo/{module['id']}",
                content=module,
            )
        )

    utilities = (
        (
            "Códigos prontos para o Studio",
            "Geradores de CPF/CNPJ e Menu Flexível com COPYCOLA validado.",
            "Ferramentas",
            "nice",
            "/nice-studio/codigos-prontos",
            ("gerador", "snippet", "menu", "copycola", "produtividade"),
        ),
        (
            "Relatório 501 e SaveToDB",
            "Publique variáveis do script e exporte os dados pelo Custom Data Report.",
            "Recursos CXone",
            "nice",
            "/nice-studio/relatorio-501",
            ("SaveToDB", "Contact ID", "Data Name", "Data Value"),
        ),
        (
            "Upload de Áudios",
            "Prepare arquivos WAV e carregue prompts para MENU e PLAY.",
            "Recursos CXone",
            "nice",
            "/nice-studio/upload-audio",
            ("WAV", "8 kHz", "CCITT", "File Browser", "ACD"),
        ),
        (
            "Quiz do Snippet",
            "Oito questões para praticar sintaxe e comportamento do Snippet.",
            "Prática",
            "nice",
            "/quiz",
            ("quiz", "exercícios", "sintaxe", "DYNAMIC", "FOREACH"),
        ),
        (
            "Studio × Composer",
            "Mapa completo de equivalências entre actions do Studio e blocks do Composer.",
            "Comparativo",
            "genesys",
            "/genesys-composer/comparativo-studio",
            ("ponte", "equivalências", "migração", "actions", "blocks"),
        ),
    )
    for title, description, section, scope, url, content in utilities:
        records.append(
            _search_record(
                title=title,
                description=description,
                section=section,
                kind="Ferramenta" if section == "Ferramentas" else "Guia",
                scope=scope,
                url=url,
                content=content,
            )
        )

    for group_index, group in enumerate(GENESYS_PALETTE_GROUPS, start=1):
        for item_index, item in enumerate(group["items"], start=1):
            records.append(
                _search_record(
                    title=item["name"],
                    description=item["description"],
                    section=f"Palette · {group['title']}",
                    kind="Action Composer",
                    scope="genesys",
                    url=f"/genesys-composer#palette-{group_index}-{item_index}",
                    content=(item, group.get("scope"), group.get("reference")),
                )
            )

    for comparison_index, comparison in enumerate(
        STUDIO_COMPOSER_COMPARISONS, start=1
    ):
        records.append(
            _search_record(
                title=f"{comparison['studio']} → {comparison['composer']}",
                description=comparison["summary"],
                section="Studio × Composer",
                kind="Comparação",
                scope="genesys",
                url=(
                    "/genesys-composer/comparativo-studio"
                    f"#comparacao-{comparison_index}"
                ),
                content=comparison,
            )
        )

    return tuple(records)


def search_content(query, scope="todos"):
    normalized_query = normalize_search_text(query)
    if not normalized_query:
        return []

    tokens = normalized_query.split()
    matches = []
    for record in SEARCH_RECORDS:
        if scope != "todos" and record["scope"] != scope:
            continue
        if not all(token in record["_search_text"] for token in tokens):
            continue

        title = record["_title_search"]
        description = record["_description_search"]
        score = 0
        if normalized_query == title:
            score += 500
        elif title.startswith(normalized_query):
            score += 250
        for token in tokens:
            if token in title:
                score += 40
            elif token in description:
                score += 15
            else:
                score += 5
        matches.append((score, record))

    matches.sort(key=lambda item: (-item[0], item[1]["title"].casefold()))
    return [record for _, record in matches]


COMMANDS, CATEGORIES = build_catalog()
GENESYS_BY_ID, GENESYS_NAVIGATION = _build_module_navigation(
    GENESYS_MODULES, "Genesys Composer"
)
STUDIO_BY_ID, STUDIO_NAVIGATION = _build_module_navigation(
    DESKTOP_STUDIO_MODULES, "NICE Desktop Studio"
)
SEARCH_RECORDS = build_search_records()
ALLOWED_GENESYS_DOCUMENTS = frozenset(
    document["filename"] for document in GENESYS_DOCUMENTS
)


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_mapping(TESTING=False, SEND_FILE_MAX_AGE_DEFAULT=3600)
    if test_config:
        app.config.update(test_config)

    @app.context_processor
    def inject_site_data():
        return {
            "categories": CATEGORIES,
            "genesys_modules": GENESYS_MODULES,
            "studio_modules": DESKTOP_STUDIO_MODULES,
        }

    @app.after_request
    def apply_response_headers(response):
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "DENY")
        response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        response.headers.setdefault(
            "Permissions-Policy", "camera=(), geolocation=(), microphone=()"
        )
        if response.mimetype == "text/html":
            response.headers.setdefault("Cache-Control", "no-cache")
            response.headers.setdefault(
                "Content-Security-Policy",
                "; ".join(
                    (
                        "default-src 'self'",
                        "base-uri 'self'",
                        "form-action 'self'",
                        "frame-ancestors 'none'",
                        "img-src 'self' data:",
                        "media-src 'self'",
                        "object-src 'self'",
                        "script-src 'self'",
                        "style-src 'self' 'unsafe-inline'",
                    )
                ),
            )
        return response

    @app.get("/")
    def home():
        return render_template(
            "home.html",
            commands=COMMANDS,
            modules=DESKTOP_STUDIO_MODULES,
            sources=DESKTOP_STUDIO_SOURCES,
        )

    @app.get("/buscar")
    def search():
        query = " ".join(request.args.get("q", "", type=str).split())
        query = query[:MAX_SEARCH_QUERY_LENGTH]
        scope = request.args.get("escopo", "todos", type=str)
        if scope not in VALID_SEARCH_SCOPES:
            scope = "todos"

        all_results = search_content(query)
        results = (
            all_results
            if scope == "todos"
            else [record for record in all_results if record["scope"] == scope]
        )
        result_counts = {
            "todos": len(all_results),
            "nice": sum(record["scope"] == "nice" for record in all_results),
            "genesys": sum(record["scope"] == "genesys" for record in all_results),
        }
        return render_template(
            "search.html",
            query=query,
            scope=scope,
            results=results,
            result_counts=result_counts,
        )

    @app.get("/nice-studio/modulo/<module_id>")
    def studio_module(module_id):
        navigation = STUDIO_NAVIGATION.get(module_id)
        if navigation is None:
            abort(404)
        return render_template(
            "studio_module.html",
            module=navigation["module"],
            previous_module=navigation["previous"],
            next_module=navigation["next"],
        )

    @app.get("/nice-studio/codigos-prontos")
    def studio_code_library():
        return render_template("studio_code_library.html")

    @app.get("/nice-studio/relatorio-501")
    def studio_report_501():
        return render_template("studio_report_501.html")

    @app.get("/nice-studio/upload-audio")
    def studio_upload_audio():
        return render_template("studio_upload_audio.html")

    @app.get("/comando/<cmd_id>")
    def documentacao(cmd_id):
        command = COMMANDS.get(cmd_id)
        if command is None:
            abort(404)
        return render_template("documentacao.html", cmd=command, cmd_id=cmd_id)

    @app.get("/quiz")
    def quiz():
        return render_template("quiz.html")

    @app.get("/genesys-composer")
    def genesys_home():
        return render_template(
            "genesys_home.html",
            platform="genesys",
            modules=GENESYS_MODULES,
            block_groups=GENESYS_BLOCK_GROUPS,
            palette_groups=GENESYS_PALETTE_GROUPS,
            palette_item_count=sum(
                len(group["items"]) for group in GENESYS_PALETTE_GROUPS
            ),
            documents=GENESYS_DOCUMENTS,
        )

    @app.get("/genesys-composer/comparativo-studio")
    def genesys_comparison():
        return render_template(
            "genesys_comparison.html",
            platform="genesys",
            comparisons=STUDIO_COMPOSER_COMPARISONS,
            glossary=COMPARISON_GLOSSARY,
        )

    @app.get("/genesys-composer/modulo/<module_id>")
    def genesys_module(module_id):
        navigation = GENESYS_NAVIGATION.get(module_id)
        if navigation is None:
            abort(404)
        return render_template(
            "genesys_module.html",
            platform="genesys",
            module=navigation["module"],
            previous_module=navigation["previous"],
            next_module=navigation["next"],
        )

    @app.get("/genesys-composer/documentos/<filename>")
    def genesys_document(filename):
        if filename not in ALLOWED_GENESYS_DOCUMENTS:
            abort(404)
        return send_from_directory(GENESYS_DOC_DIR, filename, as_attachment=False)

    @app.errorhandler(404)
    def not_found(error):
        page_platform = "genesys" if request.path.startswith("/genesys-composer") else None
        return render_template("404.html", platform=page_platform), 404

    @app.errorhandler(500)
    def internal_server_error(error):
        app.logger.error("Erro não tratado ao renderizar o FlowBase", exc_info=error)
        page_platform = "genesys" if request.path.startswith("/genesys-composer") else None
        return render_template("500.html", platform=page_platform), 500

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG") == "1")
