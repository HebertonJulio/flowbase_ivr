# FlowBase

Portal técnico e de aprendizagem para NICE CXone Desktop Studio e Genesys Composer 8.1.5. O projeto reúne trilhas, comandos, exemplos, geradores, documentos oficiais e um comparativo entre plataformas em uma aplicação Flask sem banco de dados.

## O que o portal oferece

- 18 módulos de aprendizagem com progresso salvo no navegador;
- 27 comandos do NICE Desktop Studio, com exemplos e referências;
- 27 actions do Genesys Composer e 27 comparações Studio × Composer;
- busca unificada, sem acentos e com filtros por plataforma;
- geradores de código para CPF/CNPJ e Menu Flexível;
- guias de Relatório 501, upload de áudio e quiz;
- favoritos, histórico recente, tema claro/escuro e navegação responsiva;
- conteúdo local: nenhuma conta, API externa ou coleta de dados é necessária.

## Executar localmente

Requer Python 3.11 ou mais recente. Não há etapa de Node.js, bundler ou compilação de frontend.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Abra `http://127.0.0.1:5000`. Para desenvolvimento com recarga automática:

```powershell
$env:FLASK_DEBUG="1"
.\.venv\Scripts\python.exe app.py
```

Remova a variável ao terminar a sessão de desenvolvimento:

```powershell
Remove-Item Env:FLASK_DEBUG -ErrorAction SilentlyContinue
```

## Execução com servidor WSGI

O `waitress` já faz parte das dependências:

```powershell
.\.venv\Scripts\waitress-serve.exe --host=127.0.0.1 --port=5000 --call app:create_app
```

Use um proxy reverso com HTTPS quando o portal for exposto fora da máquina local.

## Testes

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

A suíte valida rotas públicas, catálogo, documentos permitidos, geradores, conteúdo pedagógico, busca, links do índice, cabeçalhos de segurança e controles essenciais da interface.

Para o smoke test opcional em Chrome, instale as dependências de desenvolvimento, mantenha o servidor em execução e rode:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe scripts\browser_smoke.py --screenshots .tools\browser-smoke
```

Esse teste usa um viewport real de 390 px para conferir menu, overflow horizontal, busca, favoritos, tema, sumário móvel e erros de console.

## Estrutura

```text
app.py                         fábrica Flask, rotas, busca e cabeçalhos
data/                          fonte estruturada do conteúdo
templates/                     páginas Jinja e shell compartilhado
static/style.css               sistema visual e responsividade
static/script.js               interações e geradores no navegador
static/theme.js                tema e estado inicial sem flash visual
documentation/                 fontes oficiais e inventários editoriais
tests/test_app.py              testes funcionais e de integridade
scripts/build_studio_content.py ferramenta editorial de atualização
```

Os tópicos de comandos ficam em `data/snippets.py` e `data/actions.py`. A trilha do NICE fica em `data/studio.py`; a do Genesys e o comparativo ficam em `data/genesys.py`. O índice de busca é criado em memória a partir dessas mesmas fontes durante a inicialização, portanto não existe catálogo paralelo para sincronizar.

## Conteúdo e documentos

O catálogo valida IDs, categorias e campos obrigatórios ao iniciar. Ícones, áudios e imagens opcionais só aparecem quando o arquivo existe. Os documentos Genesys são servidos por uma lista explícita de nomes permitidos; outros caminhos retornam 404.

A síntese do NICE parte de 656 páginas oficiais revisadas e permanece em `documentation/nice_studio`. As fontes do Genesys permanecem em `documentation/genesys_composer`.

## Dados locais e privacidade

Progresso, tema, favoritos e páginas recentes usam somente `localStorage` ou `sessionStorage` do navegador. Esses dados não saem do dispositivo e podem ser removidos limpando os dados do site. URLs recuperadas desse armazenamento são aceitas apenas quando pertencem à mesma origem do portal.

## Segurança e operação

Respostas HTML recebem CSP restritiva, proteção contra iframe, bloqueio de detecção indevida de MIME, política de referência e restrições de câmera, microfone e geolocalização. Arquivos estáticos usam cache curto; HTML exige revalidação. O portal não possui autenticação porque não processa dados privados nem oferece operações de escrita no servidor.

O conteúdo foi revisado editorialmente em 22/07/2026. Como as plataformas podem evoluir, confirme regras críticas na documentação oficial antes de aplicá-las em produção.
