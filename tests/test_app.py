import html as html_module
import re
import unittest
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

from app import (
    COMPARISON_GLOSSARY,
    CATEGORIES,
    COMMANDS,
    DESKTOP_STUDIO_MODULES,
    GENESYS_MODULES,
    GENESYS_PALETTE_GROUPS,
    SEARCH_RECORDS,
    STUDIO_COMPOSER_COMPARISONS,
    create_app,
    normalize_search_text,
    search_content,
)


class StudioAppTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app({"TESTING": True})
        self.client = self.app.test_client()

    def test_public_routes(self):
        for path in (
            "/",
            "/quiz",
            "/comando/assign",
            "/comando/menu",
            "/nice-studio/codigos-prontos",
            "/nice-studio/relatorio-501",
            "/nice-studio/upload-audio",
        ):
            with self.subTest(path=path):
                self.assertEqual(self.client.get(path).status_code, 200)

    def test_unknown_command_uses_custom_404(self):
        response = self.client.get("/comando/inexistente")
        self.assertEqual(response.status_code, 404)
        self.assertIn("Página não encontrada".encode(), response.data)

    def test_catalog_contains_every_command_once(self):
        catalog_ids = [item["id"] for items in CATEGORIES.values() for item in items]
        self.assertCountEqual(catalog_ids, COMMANDS)
        self.assertEqual(len(catalog_ids), len(set(catalog_ids)))

    def test_required_static_assets_exist(self):
        for path in (
            "/static/style.css",
            "/static/script.js",
            "/static/theme.js",
            "/static/favicon.svg",
        ):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)
                response.close()

    def test_search_index_covers_every_public_content_collection(self):
        expected_count = (
            len(COMMANDS)
            + len(DESKTOP_STUDIO_MODULES)
            + len(GENESYS_MODULES)
            + 5
            + sum(len(group["items"]) for group in GENESYS_PALETTE_GROUPS)
            + len(STUDIO_COMPOSER_COMPARISONS)
        )
        self.assertEqual(len(SEARCH_RECORDS), expected_count)
        self.assertEqual(len(SEARCH_RECORDS), 104)

        for path in sorted({record["url"].split("#", 1)[0] for record in SEARCH_RECORDS}):
            with self.subTest(path=path):
                self.assertEqual(self.client.get(path).status_code, 200)

    def test_search_is_accent_insensitive_ranked_and_scoped(self):
        self.assertEqual(normalize_search_text("Áudio e AÇÃO"), "audio e acao")

        nice_results = search_content("áudio", "nice")
        self.assertTrue(nice_results)
        self.assertTrue(all(result["scope"] == "nice" for result in nice_results))
        self.assertIn("Upload de Áudios", {result["title"] for result in nice_results})

        genesys_results = search_content("composer", "genesys")
        self.assertTrue(genesys_results)
        self.assertTrue(all(result["scope"] == "genesys" for result in genesys_results))

    def test_search_route_filters_results_and_escapes_the_query(self):
        response = self.client.get("/buscar?q=audio&escopo=nice")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Upload de Áudios".encode(), response.data)
        self.assertNotIn(b'class="search-result-mark genesys"', response.data)

        invalid_scope = self.client.get("/buscar?q=menu&escopo=inexistente")
        self.assertIn(b'href="/buscar?q=menu&amp;escopo=todos" class="active"', invalid_scope.data)

        escaped = self.client.get("/buscar?q=%3Cscript%3Ealert(1)%3C/script%3E")
        self.assertNotIn(b"<script>alert(1)</script>", escaped.data)
        self.assertIn(b"&lt;script&gt;alert(1)&lt;/script&gt;", escaped.data)

    def test_html_responses_apply_security_and_cache_headers(self):
        response = self.client.get("/")
        self.assertEqual(response.headers["X-Content-Type-Options"], "nosniff")
        self.assertEqual(response.headers["X-Frame-Options"], "DENY")
        self.assertEqual(response.headers["Referrer-Policy"], "strict-origin-when-cross-origin")
        self.assertIn("microphone=()", response.headers["Permissions-Policy"])
        self.assertIn("default-src 'self'", response.headers["Content-Security-Policy"])
        self.assertEqual(response.headers["Cache-Control"], "no-cache")

    def test_discovery_and_local_productivity_controls_are_rendered(self):
        home = self.client.get("/").data
        search_page = self.client.get("/buscar").data
        script_response = self.client.get("/static/script.js")
        script = script_response.data

        try:
            self.assertIn(b'id="headerSearchInput"', home)
            self.assertIn(b'data-continue-learning', home)
            self.assertIn(b'id="favoriteButton"', home)
            self.assertIn(b'data-local-list="recent"', search_page)
            self.assertIn(b'data-local-list="favorites"', search_page)
            self.assertIn(b"flowbase-recent-pages-v1", script)
            self.assertIn(b"flowbase-favorite-pages-v1", script)
        finally:
            script_response.close()

    def test_public_pages_have_unique_ids_and_alternative_text_for_images(self):
        paths = [
            "/",
            "/buscar",
            "/quiz",
            "/nice-studio/codigos-prontos",
            "/nice-studio/relatorio-501",
            "/nice-studio/upload-audio",
            "/genesys-composer",
            "/genesys-composer/comparativo-studio",
            *(f"/comando/{command_id}" for command_id in COMMANDS),
            *(f"/nice-studio/modulo/{module['id']}" for module in DESKTOP_STUDIO_MODULES),
            *(f"/genesys-composer/modulo/{module['id']}" for module in GENESYS_MODULES),
        ]

        for path in paths:
            with self.subTest(path=path):
                page = self.client.get(path).get_data(as_text=True)
                ids = re.findall(r'\bid="([^"]+)"', page)
                duplicates = [value for value, count in Counter(ids).items() if count > 1]
                images_without_alt = [
                    tag
                    for tag in re.findall(r"<img\b[^>]*>", page)
                    if not re.search(r"\balt=", tag)
                ]
                unsafe_blank_links = [
                    tag
                    for tag in re.findall(r"<a\b[^>]*>", page)
                    if 'target="_blank"' in tag and 'rel="noopener"' not in tag
                ]
                self.assertEqual(duplicates, [])
                self.assertEqual(images_without_alt, [])
                self.assertEqual(unsafe_blank_links, [])

    def test_internal_links_and_fragments_resolve(self):
        source_paths = [
            "/",
            "/buscar",
            "/quiz",
            "/nice-studio/codigos-prontos",
            "/nice-studio/relatorio-501",
            "/nice-studio/upload-audio",
            "/genesys-composer",
            "/genesys-composer/comparativo-studio",
            *(f"/comando/{command_id}" for command_id in COMMANDS),
            *(f"/nice-studio/modulo/{module['id']}" for module in DESKTOP_STUDIO_MODULES),
            *(f"/genesys-composer/modulo/{module['id']}" for module in GENESYS_MODULES),
        ]
        cache = {}

        def get_internal(path):
            if path not in cache:
                response = self.client.get(path)
                markup = (
                    response.get_data(as_text=True)
                    if response.mimetype in {
                        "text/html",
                        "image/svg+xml",
                        "text/css",
                        "text/javascript",
                    }
                    else ""
                )
                cache[path] = response.status_code, markup
                response.close()
            return cache[path]

        for source_path in source_paths:
            _, page = get_internal(source_path)
            for raw_href in re.findall(r'href="([^"]+)"', page):
                href = html_module.unescape(raw_href)
                parsed = urlsplit(href)
                if parsed.scheme or parsed.netloc:
                    continue
                target_path = parsed.path or source_path
                if not target_path.startswith("/"):
                    continue
                requested_path = target_path
                if parsed.query:
                    requested_path += f"?{parsed.query}"
                status_code, target = get_internal(requested_path)
                with self.subTest(source=source_path, target=href):
                    self.assertLess(status_code, 400)
                    if parsed.fragment and target:
                        fragment = re.escape(unquote(parsed.fragment))
                        self.assertRegex(target, rf'\bid=["\']{fragment}["\']')

    def test_variable_topics_use_new_tabler_icons(self):
        expected_icons = (
            "tabler-assign.svg",
            "tabler-dynamic.svg",
            "tabler-api.svg",
            "tabler-global.svg",
        )
        page = self.client.get("/").data
        for filename in expected_icons:
            with self.subTest(filename=filename):
                self.assertIn(filename.encode(), page)
                response = self.client.get(f"/static/images/{filename}")
                self.assertEqual(response.status_code, 200)
                self.assertIn(b"<svg", response.data)
                response.close()

    def test_missing_optional_images_are_not_rendered(self):
        response = self.client.get("/comando/menu")
        self.assertNotIn(b"menu_canvas.png", response.data)

    def test_api_practice_explains_the_complete_request_flow(self):
        page = self.client.get("/comando/chamar_API").data
        for text in (
            "Entenda a viagem da requisição",
            "Vocabulário sem complicação",
            "GetRESTProxy()",
            "proxy.MakeRestRequest",
            "Endpoint / URL",
            "Payload / body",
            "proxy.StatusCode",
            "ProxyTimeoutSeconds",
            "Na prática, linha por linha",
            "Consulta GET",
            "Envio POST",
        ):
            with self.subTest(text=text):
                self.assertIn(text.encode(), page)
        self.assertNotIn("__httpstatuscode contém".encode(), page)

    def test_page_has_accessibility_basics(self):
        page = self.client.get("/").data
        self.assertIn(b'class="skip-link"', page)
        self.assertIn(b'aria-controls="sidebar"', page)
        self.assertIn(b'aria-label="Ocultar trilha"', page)
        self.assertIn(b'aria-expanded="true"', page)
        self.assertIn(b'lang="pt-BR"', page)

    def test_studio_trail_navigation_starts_collapsed(self):
        page = self.client.get("/").data
        self.assertIn(b'data-collapsible-nav', page)
        self.assertIn(b'aria-controls="studioTrailNavigation"', page)
        self.assertIn(b'aria-expanded="false"', page)
        self.assertIn(b'id="studioTrailNavigation" data-collapsible-content hidden', page)

    def test_code_navigation_groups_logic_and_actions(self):
        page = self.client.get("/").data
        self.assertIn(b"Condicionais", page)
        self.assertIn(b"Loops", page)
        self.assertIn(b'aria-controls="codeNavigation"', page)
        self.assertIn(b'id="codeNavigation" data-collapsible-content hidden', page)

    def test_report_501_tutorial_is_complete(self):
        page = self.client.get("/nice-studio/relatorio-501").data
        for text in (
            "501 e SaveToDB",
            "Custom Data Report",
            "nome.savetodb(1)",
            "caminho_ura.savetodb(1)",
            "Contact_ID",
            "Data_Name",
            "Data_Value",
            "713050174625",
            "lista_sp",
            "SP002|",
            "Por que o Contact ID",
            "400 caracteres",
            "Entre na BU correta",
            "Download de dados de ACD",
            "Incluir Nomes de Campo",
            "report-501-apps.png",
            "report-501-data-download.png",
            "report-501-selection.png",
        ):
            with self.subTest(text=text):
                self.assertIn(text.encode(), page)

    def test_upload_audio_tutorial_is_complete(self):
        page = self.client.get("/nice-studio/upload-audio").data
        for text in (
            "Upload de",
            "MENU",
            "PLAY",
            "File Browser",
            "64 kbps",
            "8 bits",
            "1 canal",
            "8 kHz",
            "CCITT",
            "Procurar arquivos ACD",
            "Um arquivo por vez",
            "Desktop Studio",
            "ASSIGN audiosPath",
            '"{audiosPath}nomeAudio.wav"',
            "upload-audio-studio-files.png",
            "upload-audio-app-selector.png",
            "upload-audio-browse-acd.png",
            "upload-audio-files-page.png",
        ):
            with self.subTest(text=text):
                self.assertIn(text.encode(), page)

    def test_studio_code_library_has_dynamic_menu_generator(self):
        page = self.client.get("/nice-studio/codigos-prontos").data
        for text in (
            "Códigos prontos para o Studio",
            "MRES",
            "try_flow",
            "INCONTROL.NET-COPYCUTCOMMAND",
            "Valida CPF/CNPJ",
            "Variável de entrada",
            "Variável de validação",
            "Variável de tipo de documento",
            "MRES_doc",
            "documento_valido",
            "Incluir o tipo do documento",
            "Copiar validador para o Studio",
            "Menu Flexível",
            "Estratégia de roteamento",
            "MENU com DEFAULT e TIMEOUT",
            "MENU com SNIPPET e CASE",
            "Default trata rejeição e Timeout trata silêncio",
            "Variável de captura do MENU",
            "Variável de roteamento do CASE",
            "Valor de global:audiosPath",
            "Valor de global:caminho",
            "Ambiente",
            "Finalizar quando tentativas forem maiores que",
            "a terceira falha segue para a mensagem final",
            "Tratamento de silêncio e rejeição",
            "Via RUNSUB — gerar 3 COPYCOLAs",
            "Caminho do subscript REJ",
            "Caminho do subscript SIL",
            "{global:caminho}Script_REJ",
            "{global:caminho}Script_SIL",
            "Marcação de Script Points",
            "{global:caminho}MarkScriptPoint",
            "Opções e destinos da URA",
            "Tool de destino",
            "RUNSCRIPT",
            "RUNSUB",
            "Caminho do script",
            "vendas",
            "suporte",
            "administração",
            "ti",
            "ath",
            "Copiar MENU principal",
            "Copiar subscript REJ",
            "Copiar subscript SIL",
        ):
            with self.subTest(text=text):
                self.assertIn(text.encode(), page)
        self.assertNotIn(b"Trata Menu", page)
        self.assertNotIn(b'id="menuGeneratorForm"', page)
        self.assertNotIn(b'id="menuMaxOption"', page)
        self.assertNotIn(b'id="menuPayloadContent"', page)
        self.assertIn(b"<strong>02</strong> geradores", page)
        self.assertIn(b"<span>SNIPPET 01</span>", page)
        self.assertIn(b"<span>FLUXO 02</span>", page)
        self.assertIn(b'id="cpfCnpjGeneratorForm"', page)
        self.assertIn(b'id="ivrCaseGeneratorForm"', page)
        self.assertIn(b'id="ivrRoutingModeDirect"', page)
        self.assertIn(b'id="ivrRoutingModeCase"', page)
        self.assertIn(b'name="ivrRoutingMode" value="direct" checked', page)
        self.assertIn(b'id="ivrRoutingModeNote"', page)
        self.assertIn(b'id="ivrRoutingVariableField" hidden', page)
        self.assertIn(b'id="ivrAudiosPath"', page)
        self.assertIn(b'id="ivrScriptsPath"', page)
        self.assertIn(b'id="ivrEnvironment"', page)
        self.assertIn(b'id="ivrAttemptLimit"', page)
        self.assertIn(b'id="ivrExceptionMode"', page)
        self.assertIn(b'id="ivrRejectionRunsubPath"', page)
        self.assertIn(b'id="ivrSilenceRunsubPath"', page)
        self.assertIn(b'id="ivrRejectionRunsubPathField" hidden', page)
        self.assertIn(b'id="ivrSilenceRunsubPathField" hidden', page)
        self.assertIn(b'id="ivrRunsubPathField" hidden', page)
        self.assertIn(b'id="ivrSubscriptPayloads" hidden', page)
        self.assertIn(b'id="ivrRejectionPayloadContent"', page)
        self.assertIn(b'id="ivrSilencePayloadContent"', page)
        self.assertIn(b'min="0" max="9"', page)
        self.assertIn(b'value="{global:caminho}MarkScriptPoint"', page)
        self.assertIn(b'id="ivrEmailConfigSection"', page)
        self.assertIn(b'id="ivrSendSpEmail"', page)
        self.assertIn(b'id="ivrEmailConfigFields" hidden', page)
        self.assertIn(b'@niceincontact.com', page)
        self.assertIn(b'Hor\xc3\xa1rio da chamada: {inicioChamadaFormatada} | Script Points: {lista_sp}', page)
        self.assertIn(b'id="ivrSectorList"', page)
        self.assertEqual(page.count(b'data-sector-row'), 5)
        self.assertEqual(page.count(b'data-sector-path-field'), 5)
        self.assertEqual(page.count(b'data-sector-path disabled'), 5)
        self.assertEqual(page.count(b'<option value="runscript">RUNSCRIPT</option>'), 5)
        self.assertGreaterEqual(page.count(b'<option value="runsub">RUNSUB</option>'), 5)
        self.assertEqual(page.count(b'<details class="generator-card">'), 2)
        self.assertEqual(page.count(b'class="generator-expand"'), 2)
        self.assertNotIn(b'<details class="generator-card" open', page)
        self.assertIn(b'data-copy-exact', page)
        self.assertIn(b'aria-current="page"', page)

        script_response = self.client.get("/static/script.js")
        try:
            script = script_response.data
            self.assertNotIn(b"const menuGeneratorForm", script)
            self.assertNotIn(b"buildMenuSnippet", script)
            self.assertNotIn(b"Caption: 'Trata Menu'", script)
            self.assertIn(b"buildCpfCnpjSnippet", script)
            self.assertIn(b"includeDocumentType", script)
            self.assertIn(b"buildIvrCasePayload", script)
            self.assertIn(b"ASSIGN global:audiosPath", script)
            self.assertIn(b"ASSIGN global:caminho", script)
            self.assertIn(b"ASSIGN global:inicioChamada = now", script)
            self.assertIn(
                b"datefmt(global:inicioChamada, \\'dd/MM/yyyy HH:mm:ss\\')",
                script,
            )
            self.assertIn(b"ASSIGN global:tentativas_rej = 0", script)
            self.assertIn(b"ASSIGN global:tentativas_sil = 0", script)
            self.assertIn(b'ASSIGN global:lista_sp = ""', script)
            self.assertIn(b'global:lista_sp.append("${scriptPointName}|")', script)
            self.assertNotIn(b'ASSIGN script_point = "${scriptPointName}"', script)
            self.assertIn(b'ASSIGN ambiente = "${environment}"', script)
            self.assertNotIn(b'ASSIGN ${menuVariable} = ""', script)
            self.assertNotIn(b'ASSIGN ${routingVariable} = ""', script)
            self.assertIn(b"variablePathPattern", script)
            self.assertIn(b"{global:caminho}MarkScriptPoint", page)
            self.assertIn(b"buildIvrCoordinates", script)
            self.assertIn(b"const branchGap = 112", script)
            self.assertIn(b"const preferredMainY = usesCase ? 368 : 384", script)
            self.assertIn(b"rejectionRowY: mainY - 128", script)
            self.assertIn(b"silenceRowY: mainY + (usesCase ? 112 : 144)", script)
            self.assertIn(b"beginX: usesCase ? 48 : 528", script)
            self.assertIn(b"menuX: usesCase ? 368 : 848", script)
            self.assertIn(b"caseX: 608", script)
            self.assertIn(b"scriptPointX: usesCase ? 800 : 1280", script)
            self.assertIn(b"? (usesScriptPoint ? 960 : 800)", script)
            self.assertIn(b": (usesScriptPoint ? 1440 : 1280)", script)
            self.assertIn(b"exceptionCounterX: 592", script)
            self.assertIn(b"exceptionX: usesCase ? 480 : 720", script)
            self.assertIn(b"validateDirectMenuLayout", script)
            self.assertIn(b"const corridorIsClear", script)
            self.assertIn(b"y - routeYs[index - 1] === 112", script)
            self.assertIn(b"occupiedCoordinates.size === payload.Actions.length", script)
            self.assertIn(b"buildTreatMenuSnippet", script)
            self.assertIn(b"ASSIGN global:tentativas_sil = global:tentativas_sil + 1", script)
            self.assertIn(b"ASSIGN global:tentativas_rej = global:tentativas_rej + 1", script)
            self.assertIn(b"caption: 'add tentativa rej'", script)
            self.assertIn(b"caption: 'add tentativa sil'", script)
            self.assertIn(b"Text: 'Timeout'", script)
            self.assertIn(b"Index: 2", script)
            self.assertIn(b"KeyName: '2'", script)
            self.assertIn(b"const usesCase = routingMode === 'case'", script)
            self.assertIn(b"routingVariableField.hidden = !usesCase", script)
            self.assertIn(b"runsubPathField.hidden = !usesScriptPointRunsub", script)
            self.assertIn(b"const canSendSpEmail = scriptPointMode === 'snippet'", script)
            self.assertIn(b"emailConfigSection.hidden = !canSendSpEmail", script)
            self.assertIn(b"validateEmailConfiguration", script)
            self.assertIn(b"rejectionRunsubPathField.hidden = !usesExceptionRunsub", script)
            self.assertIn(b"route.destination === 'runscript'", script)
            self.assertIn(b"route.destination === 'runsub'", script)
            self.assertEqual(script.count(b"caption: route.name"), 4)
            self.assertNotIn(b"caption: `Play ${route.name}`", script)
            self.assertNotIn(b"caption: `ATH ${route.name}`", script)
            self.assertNotIn(b"caption: `RUNSCRIPT ${route.name}`", script)
            self.assertNotIn(b"caption: `RUNSUB ${route.name}`", script)
            self.assertIn(b"`SP${String(route.index + 1).padStart(3, '0')}`", script)
            self.assertNotIn(b"`SP_${String(route.index + 1)", script)
            self.assertIn(b"caption: 'maxREJ'", script)
            self.assertIn(b"caption: 'maxSIL'", script)
            self.assertIn(b"caption: 'Runsub REJ'", script)
            self.assertIn(b"caption: 'Runsub SIL'", script)
            self.assertIn(b"buildExceptionSubscriptPayload", script)
            self.assertIn(b"validateExceptionSubscriptPayload", script)
            self.assertIn(b"finaliza_invalido.wav", script)
            self.assertIn(b"finaliza_silencio.wav", script)
            self.assertIn(b"invalido.wav", script)
            self.assertIn(b"silencio.wav", script)
            self.assertIn("Opção inválida, vamos tentar novamente.".encode(), script)
            self.assertIn("Olá, você ainda está aí?".encode(), script)
            self.assertIn(b"ifBranches", script)
            self.assertIn(b"validateGeneratedPayload", script)
            self.assertIn(b"caseAction.Parameters.length === 1", script)
            self.assertIn(b"extraBranch.KeyName === branch.Text", script)
            self.assertIn(b"22050500-6dc0-4949-af9c-1e52975f141d", script)
            self.assertIn(b"6695ba9c-e1d6-4f3c-a15a-94f1400e3169", script)
            self.assertIn(b"b64a6796-4f66-4b1b-a9b5-3af926ab4b7c", script)
            self.assertIn(b"29864722-5314-434e-9d61-6e2019a0d9fd", script)
            self.assertIn(b"7d5d3b99-df55-4ccc-a78a-981b3f99f5be", script)
            self.assertIn(b"f8b958d0-8cd3-40df-97d3-5862930b0807", script)
            self.assertIn(b"93232e99-d607-4e7d-9300-17986d70da3c", script)
            self.assertIn(b"ea1363d4-fade-4cac-b15e-c4c514c2f9b5", script)
            self.assertIn(b"933f7543-0cd4-4bb3-a403-fbfe14f4d34c", script)
            self.assertIn(
                "Horário da chamada: {inicioChamadaFormatada} | Script Points: {lista_sp}".encode(),
                script,
            )
            self.assertIn(b"onReleaseAction.DefaultNextAction?.ActionID === emailAction?.ActionID", script)
            self.assertIn(b"const releaseY = Math.max(lowestRouteY, layout.silenceHangupY) + 128", script)
            self.assertNotIn(b"93232e99-d607-4e7d-9300-17986d70da3c1", script)
            self.assertIn(b"payloadLibraryIdsAreValid", script)
            self.assertIn(b"[0-9a-f]{12}", script)
            self.assertIn(b"689a4a1b-fa0d-47b3-9a02-cbeb4735f08f", script)
            self.assertIn(b"b333da63-33c8-4297-a58a-e9546cf7f0f2", script)
            self.assertIn(b"INCONTROL.NET-COPYCUTCOMMAND", script)
        finally:
            script_response.close()

        style_response = self.client.get("/static/style.css")
        try:
            styles = style_response.data
            self.assertIn(b".variable-form [hidden] { display: none !important; }", styles)
            self.assertIn(b".ivr-builder-form { grid-template-columns: 1fr; gap: 30px;", styles)
            self.assertIn(b".sector-list { display: grid; gap: 16px;", styles)
            self.assertIn(b".sector-row .sector-path-field { grid-column: 1 / 3; }", styles)
        finally:
            style_response.close()

    def test_nice_studio_layout_guidelines_record_the_validated_coordinates(self):
        documentation_dir = Path(__file__).resolve().parents[1] / "documentation" / "nice_studio"
        readme = (documentation_dir / "README.md").read_text(encoding="utf-8")
        guidelines = (documentation_dir / "LAYOUT_GUIDELINES.md").read_text(encoding="utf-8")
        study_notes = (documentation_dir / "STUDY_NOTES.md").read_text(encoding="utf-8")

        self.assertIn("LAYOUT_GUIDELINES.md", readme)
        self.assertIn("árvore de rejeição fica acima", study_notes)
        self.assertIn("proibido retornar diretamente ao MENU", study_notes)
        self.assertIn("não deve inicializar a variável de captura", study_notes)
        self.assertIn("global:inicioChamada", study_notes)
        self.assertIn("três COPYCOLAs", study_notes)
        self.assertIn("{global:caminho}MarkScriptPoint", study_notes)
        self.assertIn("corredor exclusivo à", study_notes)
        self.assertIn("direita do MENU", study_notes)
        self.assertIn("nenhuma conexão", study_notes)
        self.assertIn("`PLAY`, `REQAGENT`,", study_notes)
        self.assertIn("`RUNSCRIPT` e `RUNSUB`", study_notes)
        self.assertIn("Campos condicionais devem ficar ocultos", study_notes)
        self.assertIn("`SP001`, `SP002`, `SP003`", study_notes)
        self.assertIn('`global:lista_sp = ""`', study_notes)
        self.assertIn('`global:lista_sp.append("SP001|")`', study_notes)
        self.assertIn("depois do último Script Point", study_notes)
        self.assertIn("Toda action de destino", study_notes)
        self.assertIn("`PLAY`, `REQAGENT`, `RUNSCRIPT` e `RUNSUB`", study_notes)
        self.assertIn("não adicionar prefixos", study_notes)
        for text in (
            "BEGIN → setVars → VOICEPARAMS → MENU → Trata Menu → CASE",
            "| MENU | 368 | 368 |",
            "| maxREJ | 480 | 240 |",
            "| Mensagem REJ | 368 | 240 |",
            "| maxSIL | 480 | 480 |",
            "| Mensagem SIL | 368 | 480 |",
            "| Destinos 1 a 5 | 800 | 144, 256, 368, 480, 592 |",
            "Menu sem CASE: corredores separados",
            "| MENU | 848 | 384 |",
            "| Contador REJ | 592 | 256 |",
            "| maxREJ / RUNSUB REJ | 720 | 256 |",
            "| Contador SIL | 592 | 528 |",
            "| maxSIL / RUNSUB SIL | 720 | 528 |",
            "| Script Points 1 a 5 | 1280 | 160, 272, 384, 496, 608 |",
            "| Destinos 1 a 5 | 1440 | 160, 272, 384, 496, 608 |",
            "nenhuma linha de conexão atravessando uma action intermediária",
            "global:tentativas_* > limite",
            "{global:caminho}Script_REJ",
            "{global:caminho}Script_SIL",
            "finaliza_invalido.wav",
            "finaliza_silencio.wav",
            "micro-grid de `112` pixels",
        ):
            with self.subTest(text=text):
                self.assertIn(text, guidelines)

    def test_flowbase_brand_is_used_across_platforms(self):
        for path in ("/", "/genesys-composer"):
            with self.subTest(path=path):
                page = self.client.get(path).data
                self.assertIn(b"FLOWBASE", page)
                self.assertIn(b"| FlowBase</title>", page)

    def test_studio_uses_complete_platform_name(self):
        page = self.client.get("/").data
        self.assertIn(b"NICE CXone Desktop Studio", page)
        self.assertIn(b"<h1>NICE CXone Desktop Studio</h1>", page)
        self.assertIn(b"<title>NICE CXone Desktop Studio | FlowBase</title>", page)

    def test_desktop_studio_learning_path_and_every_module(self):
        home = self.client.get("/").data
        for text in (
            "Desktop Studio não é o Studio web",
            "Nove módulos em ordem de uso",
            "656",
            "XML",
            "Windows + .NET 4.8",
            "Siglas que aparecem o tempo todo",
            "Fontes oficiais",
        ):
            with self.subTest(text=text):
                self.assertIn(text.encode(), home)

        self.assertEqual(
            home.count(b'data-module-card="desktop-'), len(DESKTOP_STUDIO_MODULES)
        )
        for module in DESKTOP_STUDIO_MODULES:
            with self.subTest(module=module["id"]):
                response = self.client.get(f"/nice-studio/modulo/{module['id']}")
                self.assertEqual(response.status_code, 200)
                self.assertIn(b"Desktop Studio", response.data)
                self.assertIn(module["title"].encode(), response.data)
                self.assertIn("Fontes oficiais NICE".encode(), response.data)
                self.assertTrue(module.get("outcome"))
                self.assertTrue(module.get("objectives"))
                self.assertTrue(module.get("sources"))

    def test_desktop_studio_content_covers_core_operational_topics(self):
        expected_by_module = {
            "desktop-fundamentos": ("Framework", ".NET Framework 4.8", "Script Errors"),
            "desktop-scripts-acoes": ("Default", "dead end", "STOP"),
            "desktop-dados-snippet": ("DYNAMIC", "global:", "Variable Redaction"),
            "desktop-voz-ura": ("DTMF", "VOICEPARAMS", "CCITT"),
            "desktop-roteamento": ("REQAGENT", "Prequeue", "holding pattern"),
            "desktop-integracoes": ("Integration Hub", "GetRESTProxy()", "32 KB"),
            "desktop-reuso": ("RUNSUB", "RUNSCRIPT", "SPAWN"),
            "desktop-testes": ("Trace Output", "Watch List", "troubleshooting"),
            "desktop-governanca": ("Lock Override", "histórico", "Studio web"),
        }
        for module_id, texts in expected_by_module.items():
            page = self.client.get(f"/nice-studio/modulo/{module_id}").data
            for text in texts:
                with self.subTest(module=module_id, text=text):
                    self.assertIn(text.encode(), page)

    def test_desktop_studio_has_practical_code_examples_and_useful_images(self):
        pages = {
            module_id: self.client.get(f"/nice-studio/modulo/{module_id}").data
            for module_id in (
                "desktop-fundamentos",
                "desktop-dados-snippet",
                "desktop-integracoes",
                "desktop-reuso",
                "desktop-testes",
            )
        }
        expected_examples = {
            "desktop-dados-snippet": (
                "Banana|Agua|Goiaba",
                "DYNAMIC objetoDinamico",
                "DYNAMIC contato FROM",
                "FUNCTION normalizarCanal",
            ),
            "desktop-integracoes": (
                "GetRESTProxy()",
                "MakeRestRequest",
                "pedido.asjson()",
                "proxy.StatusCode",
            ),
            "desktop-reuso": (
                "DYNAMIC retorno",
                "ReturnVariable = retornoSubscript",
                "DYNAMIC resultado FROM retornoSubscript",
            ),
            "desktop-testes": ("TRACE", "trim()", "lower()"),
        }
        for module_id, examples in expected_examples.items():
            for example in examples:
                with self.subTest(module=module_id, example=example):
                    self.assertIn(example.encode(), pages[module_id])

        expected_images = (
            ("desktop-fundamentos", "nice-desktop-interface.png"),
            ("desktop-dados-snippet", "nice-dynamic-debugger.png"),
            ("desktop-testes", "nice-desktop-trace-output.png"),
        )
        for module_id, filename in expected_images:
            with self.subTest(module=module_id, image=filename):
                self.assertIn(filename.encode(), pages[module_id])
                response = self.client.get(f"/static/images/{filename}")
                self.assertEqual(response.status_code, 200)
                self.assertTrue(response.data.startswith(b"\x89PNG"))
                response.close()

        self.assertIn(b"data-copy=", pages["desktop-dados-snippet"])
        self.assertIn("Resultado esperado".encode(), pages["desktop-dados-snippet"])

    def test_genesys_routes_and_every_module(self):
        paths = ["/genesys-composer"] + [
            f"/genesys-composer/modulo/{module['id']}" for module in GENESYS_MODULES
        ]
        for path in paths:
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)
                self.assertIn(b"Genesys Composer", response.data)

    def test_genesys_documents_are_whitelisted(self):
        allowed = self.client.head(
            "/genesys-composer/documentos/Genesys_Composer_Deployment.pdf"
        )
        blocked = self.client.get(
            "/genesys-composer/documentos/arquivo-nao-cadastrado.pdf"
        )
        self.assertEqual(allowed.status_code, 200)
        self.assertEqual(blocked.status_code, 404)
        allowed.close()
        blocked.close()

    def test_genesys_source_coverage_is_visible(self):
        page = self.client.get("/genesys-composer").data
        self.assertIn(b"1.533", page)
        self.assertIn(b"Genesys_Composer_Help.pdf", page)
        self.assertIn(b"genesys-composer-interface.jpg", page)
        self.assertIn(b"Seu progresso", page)
        self.assertIn("Glossário essencial".encode(), page)
        self.assertIn(b'class="hero-footer"', page)
        self.assertIn(b'class="source-proof"', page)
        self.assertIn(b"Callflow ou Workflow?", page)
        self.assertIn("Callflow conversa com o cliente".encode(), page)
        self.assertIn("Workflow decide o tratamento da interação".encode(), page)
        self.assertIn("Escolha o caminho de acordo com seu objetivo".encode(), page)
        self.assertIn("FASE 1 · BASE".encode(), page)
        self.assertIn("FASE 2 · CONSTRUÇÃO".encode(), page)
        self.assertIn("FASE 3 · ENTREGA".encode(), page)
        self.assertEqual(page.count(b'class="module-outcome"'), len(GENESYS_MODULES))

    def test_genesys_palette_explains_every_action_from_reference(self):
        page = self.client.get("/genesys-composer").data
        expected_items = sum(len(group["items"]) for group in GENESYS_PALETTE_GROUPS)
        self.assertEqual(len(GENESYS_PALETTE_GROUPS), 10)
        self.assertEqual(expected_items, 27)
        self.assertEqual(page.count(b'class="palette-group"'), len(GENESYS_PALETTE_GROUPS))
        self.assertEqual(page.count(b'class="palette-action"'), expected_items)
        for group in GENESYS_PALETTE_GROUPS:
            self.assertIn(group["title"].encode(), page)
            for item in group["items"]:
                with self.subTest(action=item["name"]):
                    self.assertIn(item["name"].encode(), page)
                    self.assertTrue(item["description"])
                    self.assertTrue(item["usage"])

    def test_every_genesys_module_has_a_didactic_outcome(self):
        for module in GENESYS_MODULES:
            with self.subTest(module=module["id"]):
                self.assertTrue(module.get("outcome"))

    def test_troubleshooting_module_explains_technical_terms(self):
        page = self.client.get("/genesys-composer/modulo/operacao").data
        for text in (
            "Vocabulário para começar",
            "Troubleshooting",
            "servidor de aplicações Java",
            "Web Application Archive",
            "Internet Information Services",
            "Genesys Voice Platform",
            "Web Services Description Language",
            "Java Database Connectivity",
            "Session Initiation Protocol",
            "Media Control Platform",
            "Interaction Process Diagram",
            "Falhas recorrentes traduzidas",
        ):
            with self.subTest(text=text):
                self.assertIn(text.encode(), page)
        self.assertEqual(page.count(b'class="term-guide"'), 1)

    def test_internal_training_additions_are_rendered_concisely(self):
        expected_by_module = {
            "primeiro-projeto": ("Importar um projeto existente", "Existing Projects into Workspace"),
            "voz-callflows": ("Retorno e finalização", "mínimo e máximo de dígitos"),
            "integracoes": ("Sessão e parâmetros no Backend", "Get, Put, Replace e Delete"),
            "validacao-debug": ("nomes de blocos duplicados", "parâmetros obrigatórios ausentes"),
            "publicacao": ("não é reconstruído automaticamente", "sempre regenere o código"),
            "operacao": ("Evite alterações simultâneas", "janela de implantação"),
        }
        for module_id, expected_texts in expected_by_module.items():
            with self.subTest(module=module_id):
                page = self.client.get(f"/genesys-composer/modulo/{module_id}").data
                self.assertIn("Treinamento interno 2025".encode(), page)
                for text in expected_texts:
                    self.assertIn(text.encode(), page)

    def test_theme_and_learning_controls_are_rendered(self):
        home = self.client.get("/genesys-composer").data
        module = self.client.get("/genesys-composer/modulo/fundamentos").data
        self.assertIn(b'id="themeToggle"', home)
        self.assertIn(b"Ativar modo escuro", home)
        self.assertIn("Ao concluir este módulo".encode(), module)
        self.assertIn(b'data-complete-module="fundamentos"', module)

    def test_platform_transition_assets_are_available(self):
        responses = {
            "script": self.client.get("/static/script.js"),
            "theme": self.client.get("/static/theme.js"),
            "styles": self.client.get("/static/style.css"),
        }
        try:
            self.assertIn(b"platform-transition-leaving", responses["script"].data)
            self.assertIn(b"nice-desktop-studio-completed-modules", responses["script"].data)
            self.assertIn(b"flowbase-platform-transition", responses["theme"].data)
            self.assertIn(b"platform-arrive", responses["styles"].data)
            self.assertIn(b"prefers-reduced-motion", responses["styles"].data)
        finally:
            for response in responses.values():
                response.close()

    def test_comparison_page_covers_the_studio_catalog(self):
        compared_ids = [item["studio_id"] for item in STUDIO_COMPOSER_COMPARISONS]
        self.assertCountEqual(compared_ids, COMMANDS)
        self.assertEqual(len(compared_ids), len(set(compared_ids)))

        page = self.client.get("/genesys-composer/comparativo-studio")
        self.assertEqual(page.status_code, 200)
        self.assertIn("Studio × Composer".encode(), page.data)
        self.assertIn(b'data-comparison-filter="voz"', page.data)
        self.assertIn(b'id="comparisonSearch"', page.data)

    def test_comparison_glossary_explains_core_acronyms(self):
        acronyms = {item[0] for item in COMPARISON_GLOSSARY}
        self.assertTrue({"GVP", "ORS", "URS", "VXML", "SCXML", "IPD"} <= acronyms)


if __name__ == "__main__":
    unittest.main()
