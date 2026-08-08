DESKTOP_STUDIO_SOURCES = (
    {
        "title": "Desktop Studio",
        "description": "Visão geral, requisitos, compatibilidade e limites em relação ao Studio web.",
        "url": "https://help.nicecxone.com/pt-br/content/studio/studio.htm",
    },
    {
        "title": "Primeiros passos",
        "description": "Instalação, interface e sequência oficial para começar a desenvolver.",
        "url": "https://help.nicecxone.com/pt-br/content/studio/gettingstarted/startusingstudio.htm",
    },
    {
        "title": "Fundamentos",
        "description": "Scripts, tipos de mídia, contatos, ações, arquivos, prompts e Snippet.",
        "url": "https://help.nicecxone.com/pt-br/content/studio/fundamentals/fundamentals.htm",
    },
    {
        "title": "Ações do Desktop Studio",
        "description": "Referência de propriedades, branches, tipos de script e exemplos das ações.",
        "url": "https://help.nicecxone.com/pt-br/content/studio/actions/studioactions.htm",
    },
    {
        "title": "Referência técnica",
        "description": "Variáveis, estruturas de dados, expressões, funções e linguagem Snippet.",
        "url": "https://help.nicecxone.com/pt-br/content/studio/guide/technicalguide.htm",
    },
    {
        "title": "Testes e depuração",
        "description": "Validação, simulação, trace, watch lists e depuração de Snippets.",
        "url": "https://help.nicecxone.com/pt-br/content/studio/testdebug/testdebugscripts.htm",
    },
)


DESKTOP_STUDIO_MODULES = (
    {
        "id": "desktop-fundamentos",
        "number": "01",
        "title": "Desktop Studio e interface",
        "summary": "Comece pela aplicação correta, entenda os requisitos do Windows e encontre cada ferramenta da interface.",
        "outcome": "Você saberá diferenciar Desktop Studio do Studio web, preparar o acesso e localizar canvas, ações, propriedades, arquivos e erros.",
        "level": "Comece aqui",
        "duration": "14 min",
        "topics": "Desktop × web · instalação · interface · primeiro script",
        "objectives": (
            "Distinguir Desktop Studio do Studio baseado em navegador.",
            "Reconhecer os requisitos e permissões básicos.",
            "Localizar as áreas usadas para criar, configurar e validar scripts.",
        ),
        "sources": (
            ("Desktop Studio", "https://help.nicecxone.com/pt-br/content/studio/studio.htm"),
            ("Instalar", "https://help.nicecxone.com/pt-br/content/studio/gettingstarted/downloadandinstallstudio.htm"),
            ("Interface", "https://help.nicecxone.com/pt-br/content/studio/gettingstarted/studiouserinterface.htm"),
        ),
        "sections": (
            {
                "title": "Qual Studio estamos estudando",
                "body": "Desktop Studio é o aplicativo legado instalado no Windows. Ele continua sendo usado para criar, gerenciar, testar e depurar scripts do CXone. O Studio sem a palavra Desktop é a aplicação mais nova, executada no navegador.",
                "bullets": (
                    "Scripts salvos nos servidores CXone podem ser abertos nas duas aplicações.",
                    "A exportação do Desktop Studio é XML; a do Studio web é JSON. Os arquivos exportados não são convertidos entre as aplicações.",
                    "Uma ação pode aparecer nas duas aplicações e, ainda assim, só permitir edição completa naquela em que foi originalmente configurada.",
                ),
                "warning": "As etapas desta trilha descrevem o Desktop Studio. Não aplique instruções de menus ou estágios exclusivos do Studio web sem confirmar a aplicação.",
            },
            {
                "title": "Requisitos e acesso",
                "body": "O Desktop Studio funciona em Windows, exige .NET Framework 4.8 ou posterior, uma conta CXone válida e permissões de Desktop Studio. O instalador deve ser obtido dentro do CXone, em Support and Downloads.",
                "steps": (
                    "Confirme que sua função possui as permissões necessárias para baixar e usar o Desktop Studio.",
                    "Baixe Studio.exe pelo CXone e execute o instalador compatível com a arquitetura do Windows.",
                    "Entre com o ambiente e as credenciais corretas da sua organização.",
                    "Aceite atualizações oferecidas pelo aplicativo e mantenha versões arquivadas apenas para diagnóstico.",
                ),
                "note": "Antivírus ou proxy corporativo podem bloquear o download ou a execução. Ajustes devem ser feitos com a equipe responsável, sem desativar a proteção por conta própria.",
            },
            {
                "title": "Mapa da interface",
                "body": "O canvas fica no centro. Ao redor dele, abas organizam ações, navegação, variáveis, propriedades, arquivos, resultados de busca e erros. A disposição pode ser personalizada e restaurada pelos menus View ou Validation.",
                "terms": (
                    ("Canvas", "Área de desenho", "Espaço em que ações são posicionadas e conectadas para formar o fluxo."),
                    ("Tools", "Ferramentas", "Paleta com as ações mais comuns, organizadas por categorias."),
                    ("Framework", "Estrutura", "Lista avançada e mais ampla de ações. Pode depender de habilitação no tenant."),
                    ("Properties", "Propriedades", "Configura a ação selecionada ou exibe as propriedades gerais do script."),
                    ("Browse / Files", "Arquivos", "Permite localizar scripts e trabalhar com arquivos armazenados no CXone."),
                    ("Script Errors", "Erros do script", "Mostra warnings e erros encontrados ao salvar ou validar."),
                ),
                "figure": {
                    "image": "nice-desktop-interface.png",
                    "alt": "Interface do NICE CXone Desktop Studio com o canvas ao centro, navegação à esquerda, arquivos à direita e painéis inferiores.",
                    "title": "Onde cada área aparece no Desktop Studio",
                    "caption": "Os números da captura destacam o menu e a barra de ferramentas, o canvas, os painéis laterais e os painéis inferiores.",
                    "source": "https://help.nicecxone.com/pt-br/content/studio/gettingstarted/studiouserinterface.htm",
                },
            },
            {
                "title": "Seu primeiro fluxo",
                "body": "Crie um script escolhendo o tipo de mídia correto, coloque BEGIN no início, adicione ações compatíveis com aquele tipo e conecte todos os resultados necessários até uma finalização válida.",
                "steps": (
                    "Clique em New e escolha o tipo de script de acordo com o canal.",
                    "Arraste ações da aba Tools para o canvas.",
                    "Altere Caption e propriedades para comunicar a função de cada ação.",
                    "Conecte branches de sucesso, Default e falha.",
                    "Salve, execute Syntax Check e teste com trace.",
                ),
            },
        ),
    },
    {
        "id": "desktop-scripts-acoes",
        "number": "02",
        "title": "Scripts, ações e branches",
        "summary": "Entenda como o contato percorre ações, conectores, condições e eventos sem ficar preso em um caminho incompleto.",
        "outcome": "Você conseguirá ler um canvas, configurar ações e desenhar caminhos seguros para sucesso, erro, timeout e resultados inesperados.",
        "level": "Base visual",
        "duration": "18 min",
        "topics": "tipos de mídia · propriedades · conectores · Default · eventos",
        "objectives": (
            "Relacionar tipo de script, canal e ações disponíveis.",
            "Explicar propriedades, branches e condições.",
            "Evitar dead ends e escolher a ação correta de término.",
        ),
        "sources": (
            ("Fundamentos", "https://help.nicecxone.com/pt-br/content/studio/fundamentals/fundamentals.htm"),
            ("Noções de ação", "https://help.nicecxone.com/pt-br/content/studio/fundamentals/actionbasics.htm"),
            ("Trabalhar com scripts", "https://help.nicecxone.com/pt-br/content/studio/fundamentals/workwithscripts.htm"),
        ),
        "sections": (
            {
                "title": "Script e tipo de mídia",
                "body": "O script define como uma interação ou processo será tratado. Seu tipo de mídia determina o canal e limita quais ações podem ser usadas. Entre os tipos estão Generic, Phone, Voicemail, Chat, Email, SMS, Work Item e Digital.",
                "bullets": (
                    "Phone modela chamadas de voz e URAs.",
                    "Generic executa automações sem representar diretamente um canal de contato.",
                    "Email, Chat, SMS, Work Item e Digital possuem ações e terminações específicas.",
                    "Nunca troque o MediaType sem revisar todas as ações e dependências do fluxo.",
                ),
            },
            {
                "title": "O que existe dentro de uma ação",
                "body": "Uma ação executa uma tarefa. Caption informa sua intenção no canvas; propriedades definem entradas e configurações; branches representam possíveis resultados; e algumas ações oferecem uma janela de editor para configuração especializada.",
                "terms": (
                    ("Caption", "Legenda", "Nome visível no canvas. Use algo como Consultar_CRM, não apenas RESTAPI."),
                    ("Property", "Propriedade", "Valor que configura a entrada ou o comportamento da ação."),
                    ("Branch", "Ramificação", "Caminho que sai da ação quando determinada condição acontece."),
                    ("Action ID", "Identificador da ação", "Número atribuído conforme ações são adicionadas e usado em trace e comparação."),
                ),
            },
            {
                "title": "Branches e Default",
                "body": "Ao ligar duas ações, o conector representa uma condição de saída da ação de origem. Default é o caminho de segurança quando nenhuma condição mais específica corresponde ao resultado.",
                "bullets": (
                    "Conecte Default em todas as ações que oferecem essa condição.",
                    "Trate OnError, OnTimeout, NoResponse e entradas inválidas quando estiverem disponíveis.",
                    "Uma branch pertence à ação de onde o conector sai, não à ação de destino.",
                    "Um dead end ocorre quando o fluxo chega a uma ação sem um caminho aplicável para continuar ou terminar.",
                ),
                "warning": "Conectar apenas OnError não substitui Default. Um resultado inesperado pode não ser classificado como erro e deixar o contato preso.",
            },
            {
                "title": "Começar e terminar corretamente",
                "body": "BEGIN inicia scripts e subscripts. A finalização depende do contexto: HANGUP encerra chamadas, EXIT encerra chat, DISCARD atende e-mail, RETURN devolve um subscript e END encerra vários tipos de script.",
                "bullets": (
                    "Use RETURN, não END, quando o subscript deve devolver o controle ao script principal.",
                    "END em um subscript também encerra o fluxo de origem.",
                    "Não use STOP como substituto de uma ação de término; ele pode deixar contatos em execução.",
                    "ONRELEASE é um evento de limpeza após a liberação do contato e não deve formar um novo ciclo operacional.",
                ),
            },
        ),
    },
    {
        "id": "desktop-dados-snippet",
        "number": "03",
        "title": "Dados, variáveis e Snippet",
        "summary": "Organize valores simples, listas, objetos JSON e regras personalizadas sem perder escopo, tipo ou rastreabilidade.",
        "outcome": "Você saberá escolher a estrutura de dados, usar variáveis com segurança e entender o núcleo da linguagem Snippet.",
        "level": "Código e dados",
        "duration": "28 min",
        "topics": "variáveis · arrays · DYNAMIC · JSON · funções · escopo",
        "objectives": (
            "Diferenciar variáveis, arrays e objetos dinâmicos.",
            "Entender tipagem, substituição, escopo e variáveis de sistema.",
            "Estruturar decisões, loops e funções em Snippet.",
        ),
        "sources": (
            ("Variáveis", "https://help.nicecxone.com/pt-br/content/studio/guide/variables.htm"),
            ("Estruturas", "https://help.nicecxone.com/pt-br/content/studio/guide/datastructures.htm"),
            ("Arrays", "https://help.nicecxone.com/pt-br/content/studio/guide/arrays.htm"),
            ("Objetos dinâmicos", "https://help.nicecxone.com/pt-br/content/studio/guide/dynamicdataobjects.htm"),
            ("Funções", "https://help.nicecxone.com/pt-br/content/studio/guide/functions.htm"),
            ("Referência técnica", "https://help.nicecxone.com/pt-br/content/studio/guide/technicalguide.htm"),
        ),
        "sections": (
            {
                "title": "Variáveis e tipos",
                "body": "Variáveis armazenam valores que mudam durante cada execução. O Studio usa tipagem implícita: o compilador interpreta o valor como string, número, data/hora ou booleano conforme a atribuição e o contexto.",
                "bullets": (
                    "Strings ficam entre aspas; números normalmente não.",
                    "Booleanos usam true/1 ou false/0 sem aspas.",
                    "Datas usadas com funções de data seguem a sintaxe específica com #.",
                    "Use ASSIGN sempre que criar ou atribuir uma variável para facilitar busca e manutenção.",
                    "A substituição {variavel} insere um valor em propriedades e strings.",
                ),
                "examples": (
                    {
                        "title": "Criar valores simples e montar uma mensagem",
                        "context": "Código de uma ação SNIPPET",
                        "intro": "Cada linha cria uma variável. O tipo é inferido pelo valor atribuído, sem declarar string, número ou booleano.",
                        "code": """ASSIGN nomeCliente = "Manuela"
ASSIGN tentativas = 0
ASSIGN autenticado = false
ASSIGN mensagem = "Olá, {nomeCliente}"

TRACE "Mensagem: {mensagem}"
TRACE "Tentativas: {tentativas} | Autenticado: {autenticado}" """,
                        "explanation": (
                            ("nomeCliente", "Texto entre aspas: o Studio interpreta como string."),
                            ("tentativas", "Número sem aspas: pode participar de cálculos e comparações."),
                            ("autenticado", "Booleano sem aspas: representa verdadeiro ou falso."),
                            ("{nomeCliente}", "Substituição: insere o conteúdo da variável dentro de outro texto."),
                        ),
                        "result": "No depurador, mensagem terá o valor “Olá, Manuela”, tentativas será 0 e autenticado será false.",
                    },
                ),
            },
            {
                "title": "Três estruturas de dados",
                "body": "Escolha a estrutura pela forma dos dados. Uma variável guarda um valor; um array guarda uma lista; um objeto DYNAMIC agrupa campos relacionados e também representa JSON ou XML.",
                "terms": (
                    ("Variável", "Um valor", "Adequada para nome, contador, estado ou outro dado isolado."),
                    ("Array", "Lista", "Adequado para itens do mesmo tipo, percorridos por índice ou FOREACH."),
                    ("DYNAMIC", "Objeto dinâmico", "Adequado para cliente.nome, cliente.cpf e outras propriedades relacionadas."),
                    ("asjson()", "Serialização JSON", "Converte um objeto em texto para armazenamento ou transmissão."),
                    ("asxml()", "Serialização XML", "Converte um objeto em XML quando a integração exige esse formato."),
                ),
                "examples": (
                    {
                        "title": "Array de texto separado por pipe",
                        "context": "Código de uma ação SNIPPET",
                        "intro": "O caractere | separa os itens. No Studio, o primeiro índice é 1, não 0.",
                        "code": """ASSIGN lista = "Banana|Agua|Goiaba"
ASSIGN primeiraOpcao = lista[1]
ASSIGN totalOpcoes = lista.count()

FOREACH item IN lista
{
  TRACE "Item atual: {item}"
}""",
                        "explanation": (
                            ('lista = "Banana|Agua|Goiaba"', "Cria um array de string com três elementos."),
                            ("lista[1]", "Lê Banana, porque arrays do Studio começam no índice 1."),
                            ("lista.count()", "Retorna a quantidade de elementos: 3."),
                            ("FOREACH", "Percorre os itens diretamente, sem controlar um índice manualmente."),
                        ),
                        "result": "O TRACE exibirá Banana, Agua e Goiaba, uma por iteração.",
                    },
                    {
                        "title": "Objeto DYNAMIC criado do zero",
                        "context": "Código de uma ação SNIPPET",
                        "intro": "Use um objeto quando os valores descrevem a mesma entidade, como um cliente. Os membros aparecem quando recebem valor.",
                        "code": """DYNAMIC objetoDinamico
ASSIGN objetoDinamico.nome = "Manuela"
ASSIGN objetoDinamico.ativo = true
ASSIGN objetoDinamico.endereco.cidade = "São Paulo"
ASSIGN objetoDinamico.endereco.uf = "SP"

ASSIGN clienteJson = "{objetoDinamico.asjson()}"
TRACE "{clienteJson}" """,
                        "explanation": (
                            ("DYNAMIC objetoDinamico", "Declara um objeto vazio."),
                            ("objetoDinamico.nome", "Cria o membro nome dentro do objeto."),
                            ("objetoDinamico.endereco.cidade", "Cria um objeto aninhado e o membro cidade."),
                            ("asjson()", "Serializa o objeto para texto JSON, útil em APIs e retornos de subscripts."),
                        ),
                        "result": "clienteJson conterá um JSON com nome, ativo e o objeto endereco.",
                    },
                    {
                        "title": "Objeto DYNAMIC carregado de um JSON",
                        "context": "Código de uma ação SNIPPET",
                        "intro": "Use FROM quando já existe uma string ou variável com JSON ou XML válido.",
                        "code": """DYNAMIC contato FROM '{"nome":"Manuela","canal":"voz"}'

ASSIGN nomeRecebido = contato.nome.$value
ASSIGN canalRecebido = contato.canal.$value
TRACE "{nomeRecebido} chegou pelo canal {canalRecebido}" """,
                        "explanation": (
                            ("FROM '{...}'", "Analisa o JSON existente e cria os membros do objeto."),
                            ("$value", "Obtém o valor literal de um membro DYNAMIC."),
                        ),
                        "result": "O objeto contato terá os membros nome e canal, acessíveis separadamente.",
                        "tip": "Para começar vazio, prefira DYNAMIC objetoDinamico. Reserve FROM para JSON ou XML válido; uma string vazia não contém uma estrutura para analisar.",
                    },
                ),
                "warning": "Membros de DYNAMIC diferenciam maiúsculas de minúsculas e erros podem aparecer apenas em runtime. Objetos e conversões JSON/XML possuem limite de 32 KB.",
            },
            {
                "title": "Sistema, escopo e subscripts",
                "body": "Variáveis predefinidas são criadas pelo sistema ou por ações. A disponibilidade varia por mídia e pelo caminho executado, por isso deve ser confirmada no trace. Variáveis criadas em subscripts são locais, salvo quando declaradas com global:.",
                "bullets": (
                    "ANI identifica normalmente o número de origem; DNIS representa o número chamado.",
                    "contactId identifica a interação; masterId relaciona contatos originados do mesmo fluxo.",
                    "Não sobrescreva variáveis predefinidas sem orientação explícita.",
                    "No subscript, use global:nome sem espaço depois dos dois pontos para devolver um valor ao escopo de origem.",
                    "Ative a exibição de globais e variáveis do sistema no Trace quando precisar investigá-las.",
                ),
                "examples": (
                    {
                        "title": "Ler variáveis do sistema e devolver um valor",
                        "context": "Código dentro de um subscript",
                        "intro": "Variáveis do script principal são lidas com global: dentro do subscript. O mesmo prefixo permite devolver um novo valor ao escopo de origem.",
                        "code": """ASSIGN telefoneOrigem = "{global:ANI}"
ASSIGN identificador = "{global:contactId}"

ASSIGN global:resultadoConsulta = "cliente_encontrado"
TRACE "Contato {identificador} veio de {telefoneOrigem}" """,
                        "explanation": (
                            ("global:ANI", "Lê no subscript a variável ANI recebida do fluxo principal."),
                            ("global:contactId", "Mantém o identificador da interação disponível para correlação."),
                            ("global:resultadoConsulta", "Cria ou atualiza um valor que continuará disponível após o RETURN."),
                        ),
                        "result": "Ao voltar para o script principal, resultadoConsulta terá o valor cliente_encontrado.",
                    },
                ),
            },
            {
                "title": "Como pensar em Snippet",
                "body": "SNIPPET adiciona código personalizado ao fluxo visual. A linguagem permite declarações, expressões, IF, SWITCH, SELECT, loops, funções e manipulação de strings, datas, arrays e objetos.",
                "steps": (
                    "Defina claramente quais valores entram e quais devem sair do trecho.",
                    "Crie variáveis com nomes que expressem seu significado.",
                    "Valide presença e formato antes de calcular ou chamar outro sistema.",
                    "Separe decisões extensas em blocos legíveis ou funções.",
                    "Use o depurador do Snippet para observar cada transformação.",
                ),
                "examples": (
                    {
                        "title": "Validar entrada com uma função",
                        "context": "Código de uma ação SNIPPET",
                        "intro": "A função concentra uma regra reutilizável. IF decide o caminho com base no valor retornado.",
                        "code": """FUNCTION normalizarCanal(valor)
{
  ASSIGN canalNormalizado = valor.lower()
  RETURN canalNormalizado
}

ASSIGN canal = normalizarCanal("VOZ")

IF canal = "voz"
{
  ASSIGN fluxoEscolhido = "atendimento_telefonico"
}
ELSE
{
  ASSIGN fluxoEscolhido = "tratamento_padrao"
}

TRACE "Fluxo: {fluxoEscolhido}" """,
                        "explanation": (
                            ("FUNCTION", "Declara uma função que recebe valor como parâmetro."),
                            ("lower()", "Converte o texto para minúsculas antes da comparação."),
                            ("RETURN", "Devolve o resultado e deve ser a última instrução da função."),
                            ("IF / ELSE", "Escolhe exatamente um dos dois tratamentos."),
                        ),
                        "result": "canal será voz e fluxoEscolhido será atendimento_telefonico.",
                    },
                ),
                "figure": {
                    "image": "nice-dynamic-debugger.png",
                    "alt": "Editor de Snippet do Desktop Studio exibindo objetos DYNAMIC e um array dinâmico na árvore de variáveis do depurador.",
                    "title": "Como arrays e objetos aparecem no depurador",
                    "caption": "Expanda valores marcados como DynamicData para conferir membros, índices e valores após executar o código.",
                    "source": "https://help.nicecxone.com/pt-br/content/studio/testdebug/debugsnippets.htm",
                },
                "note": "Ações são preferíveis para operações simples e visuais. SNIPPET é útil quando concentra regras relacionadas e reduz um canvas artificialmente grande.",
            },
            {
                "title": "Segurança dos dados",
                "body": "Trace, logs e screen pops podem expor informações pessoais ou credenciais. Configure Variable Redaction para dados sensíveis e evite inserir senhas, tokens ou segredos diretamente no script.",
                "bullets": (
                    "Redação oculta valores em trace e logs, mas não corrige um desenho inseguro.",
                    "Integration Hub é a opção indicada para informações que exigem proteção adicional.",
                    "Registre somente os dados necessários para diagnóstico.",
                    "Revise setscreenpop() e savetodb() antes de aplicá-los a informações pessoais.",
                ),
            },
        ),
    },
    {
        "id": "desktop-voz-ura",
        "number": "04",
        "title": "Voz, prompts e URA",
        "summary": "Construa uma conversa compreensível com áudio, TTS, menus, DTMF e tratamento explícito de silêncio ou entrada inválida.",
        "outcome": "Você conseguirá estruturar uma URA que informa, coleta, confirma e se recupera de falhas sem aprisionar o cliente.",
        "level": "Canal de voz",
        "duration": "24 min",
        "topics": "PLAY · MENU · TTS · DTMF · VOICEPARAMS",
        "objectives": (
            "Diferenciar prompt gravado, TTS e entrada DTMF.",
            "Configurar MENU e seus caminhos de saída.",
            "Planejar repetição, timeout, confirmação e fallback.",
        ),
        "sources": (
            ("Prompts", "https://help.nicecxone.com/pt-br/content/studio/fundamentals/prompts.htm"),
            ("Gerenciar prompts", "https://help.nicecxone.com/pt-br/content/studio/fundamentals/manageprompts.htm"),
            ("MENU", "https://help.nicecxone.com/pt-br/content/studio/actions/menu/menu.htm"),
        ),
        "sections": (
            {
                "title": "Prompt é a fala da URA",
                "body": "Prompt é qualquer mensagem reproduzida para o contato. Pode ser um WAV gravado, texto convertido em voz por TTS ou uma sequência que combina os dois.",
                "terms": (
                    ("IVR / URA", "Interactive Voice Response", "Menu automatizado que informa, coleta entradas e direciona chamadas."),
                    ("TTS", "Text-to-Speech", "Serviço que converte texto em fala."),
                    ("DTMF", "Dual-Tone Multi-Frequency", "Tons enviados quando o cliente pressiona teclas do telefone."),
                    ("Sequence", "Sequência do prompt", "Ordem e formatação dos trechos de áudio, texto e variáveis."),
                ),
            },
            {
                "title": "PLAY, MENU e VOICEPARAMS",
                "body": "PLAY reproduz uma mensagem sem criar opções. MENU reproduz o prompt, coleta uma entrada e direciona o contato por branches. VOICEPARAMS define configurações de voz e idioma usadas pelo TTS.",
                "bullets": (
                    "Use PLAY para informar e MENU para perguntar ou oferecer escolhas.",
                    "Dê nomes diferentes às variáveis de MENU quando os valores precisarem ser preservados.",
                    "No Sequence Editor do Desktop Studio, grave áudio, escolha WAV existente ou monte TTS com a formatação correta.",
                    "Cada sequência TTS possui limite de 300 caracteres; divida textos maiores.",
                ),
            },
            {
                "title": "Áudio e texto bem formatados",
                "body": "Arquivos de prompt devem estar no armazenamento CXone e seguir o formato de telefonia esperado. Para o serviço nativo, a referência oficial especifica WAV não comprimido, 64 kbps, 8 bits, mono, 8 kHz e CCITT μ-Law.",
                "bullets": (
                    "Coloque nomes de arquivos entre aspas e evite espaços nos nomes.",
                    "Use caracteres de referência da Sequence para números, datas, horas, valores monetários e soletração.",
                    "Inclua variáveis entre chaves e aplique o tipo de leitura adequado.",
                    "Ouça o resultado pelo telefone; um texto correto pode soar confuso quando sintetizado.",
                ),
            },
            {
                "title": "Todos os caminhos do MENU",
                "body": "MENU pode sair por uma opção personalizada, terminador, máximo de dígitos, timeout, intervalo entre dígitos ou Default. Cada resultado precisa levar a uma resposta compreensível.",
                "steps": (
                    "Apresente primeiro o nome do destino e depois a tecla.",
                    "Defina opções válidas e uma variável de saída descritiva.",
                    "Trate OnTimeout e OnInterDigitTimeout.",
                    "Use Default para entrada inválida e ofereça nova tentativa.",
                    "Limite repetições e ofereça agente, retorno ou finalização segura.",
                ),
            },
        ),
    },
    {
        "id": "desktop-roteamento",
        "number": "05",
        "title": "Fila, agentes e eventos",
        "summary": "Leve o contato da URA à fila, mantenha uma espera útil e trate resposta, transferência, liberação e término.",
        "outcome": "Você saberá solicitar um agente, reconhecer estados do contato e desenhar a espera e os eventos da chamada.",
        "level": "Roteamento",
        "duration": "22 min",
        "topics": "REQAGENT · skill · fila · ONANSWER · espera · transferência",
        "objectives": (
            "Explicar skill, prioridade, proficiência e fila.",
            "Montar um holding pattern com fallback.",
            "Usar eventos sem duplicar ou interromper o fluxo principal.",
        ),
        "sources": (
            ("REQAGENT", "https://help.nicecxone.com/pt-br/content/studio/actions/reqagent/reqagent.htm"),
            ("ONANSWER", "https://help.nicecxone.com/pt-br/content/studio/actions/onanswer/onanswer.htm"),
            ("BLINDXFER", "https://help.nicecxone.com/pt-br/content/studio/actions/blindxfer/blindxfer.htm"),
        ),
        "sections": (
            {
                "title": "Da URA para a fila",
                "body": "REQAGENT solicita um agente que possua a ACD skill configurada. Se ninguém estiver disponível, o contato entra em fila. Nesse ponto, o estado muda de Prequeue para Queued.",
                "terms": (
                    ("ACD", "Automatic Call Distribution", "Distribuição automática das interações para os recursos adequados."),
                    ("Skill", "Competência ACD", "Configuração usada para rotear interações a agentes habilitados."),
                    ("Proficiency", "Proficiência", "Faixa de domínio exigida do agente para aquela skill."),
                    ("Priority", "Prioridade", "Valor que influencia a posição relativa do contato na fila."),
                    ("Queue", "Fila", "Estado de espera enquanto o CXone procura um agente elegível."),
                ),
            },
            {
                "title": "Holding pattern",
                "body": "O caminho depois de REQAGENT representa o que acontece enquanto o contato espera. Ele pode tocar música, informar posição ou tempo estimado, oferecer voicemail e ampliar gradualmente o conjunto de agentes.",
                "bullets": (
                    "Evite um LOOP infinito sem tempo máximo ou saída alternativa.",
                    "Atualize proficiência ou atributos de roteamento com critério e considerando impactos em WFM.",
                    "Informe ao cliente o que está acontecendo e ofereça opções reais.",
                    "Conecte OnError e mantenha fallback para indisponibilidade da skill.",
                ),
            },
            {
                "title": "Eventos da interação",
                "body": "Ações de evento ficam aguardando mudanças no contato. ONANSWER executa quando o agente atende; ONHOLD reage à espera; ONTRANSFER ao processo de transferência; ONRELEASE à liberação do contato.",
                "bullets": (
                    "Eventos são pontos de entrada assíncronos, não etapas comuns ligadas em sequência ao BEGIN.",
                    "Use-os para tarefas específicas daquele momento, como screen pop, registro ou limpeza.",
                    "Evite repetir operações que já ocorreram no fluxo principal.",
                    "Confirme no trace qual evento disparou e quais variáveis existiam naquele instante.",
                ),
            },
            {
                "title": "Transferir ou terminar",
                "body": "BLINDXFER transfere sem manter o script em uma conferência assistida. HANGUP encerra a chamada. END encerra o script e o contato em vários tipos de mídia, mas seu comportamento muda em Digital.",
                "warning": "Escolha a ação de término pelo tipo de script. Encerrar lógica não significa sempre encerrar o contato, especialmente em canais digitais.",
            },
        ),
    },
    {
        "id": "desktop-integracoes",
        "number": "06",
        "title": "APIs, dados externos e arquivos",
        "summary": "Escolha o mecanismo de integração, envie dados com segurança e trate status, timeout, formato e indisponibilidade.",
        "outcome": "Você saberá decidir entre REST API, Integration Hub, ações de API e GetRESTProxy, além de planejar banco e arquivos.",
        "level": "Integrações",
        "duration": "28 min",
        "topics": "REST API · Integration Hub · GetRESTProxy · DB Connector · arquivos",
        "objectives": (
            "Escolher o recurso de integração adequado.",
            "Explicar endpoint, headers, payload, JSON e status HTTP.",
            "Planejar autenticação, timeout, limites e fallback.",
        ),
        "sources": (
            ("APIs e scripts", "https://help.nicecxone.com/pt-br/content/studio/advanced/apis/apisandscripts.htm"),
            ("API via SNIPPET", "https://help.nicecxone.com/pt-br/content/studio/advanced/apis/apicallsfromsnippetaction.htm"),
            ("DB Connector", "https://help.nicecxone.com/pt-br/content/studio/advanced/dbconnector/dbconnector.htm"),
            ("Arquivos", "https://help.nicecxone.com/pt-br/content/studio/fundamentals/fundamentals.htm"),
        ),
        "sections": (
            {
                "title": "Escolha antes de programar",
                "body": "Há mais de uma forma de integrar. Para REST/JSON, prefira REST API ou Integration Hub quando atendem ao caso. Ações de API chamam operações CXone específicas. GetRESTProxy dentro de SNIPPET é uma opção suportada, mas não é a primeira escolha para carga elevada.",
                "terms": (
                    ("REST API action", "Ação REST API", "Realiza chamadas REST síncronas com retorno e branches próprios."),
                    ("Integration Hub", "Central de integração", "Gerencia conexões, requisições e informações sensíveis fora do código."),
                    ("API action", "Ação de API CXone", "Representa uma operação específica de API disponível na paleta apropriada."),
                    ("GetRESTProxy()", "Proxy REST no Snippet", "Cria o objeto usado por MakeRestRequest() para REST ou SOAP/XML."),
                    ("DB Connector", "Conector de banco", "Serviço separado que intermedeia operações com bancos compatíveis."),
                ),
            },
            {
                "title": "Anatomia de uma requisição",
                "body": "O endpoint indica o recurso, o verbo expressa a intenção, headers carregam metadados ou autenticação, payload é o corpo enviado e a resposta combina conteúdo e resultado HTTP.",
                "bullets": (
                    "GET consulta; POST normalmente envia ou cria; PUT substitui; PATCH altera parte; DELETE remove.",
                    "Content-Type descreve o corpo enviado; Accept informa o formato esperado na resposta.",
                    "Objetos DYNAMIC podem ser serializados com asjson() ou asxml().",
                    "Valide códigos 2xx, 4xx, 5xx, timeout e resposta inválida separadamente.",
                ),
                "examples": (
                    {
                        "title": "Consulta GET com GetRESTProxy",
                        "context": "Código de uma ação SNIPPET",
                        "intro": "Este exemplo consulta um cliente. O endpoint é ilustrativo e deve ser substituído pelo endereço autorizado da sua operação.",
                        "code": """ASSIGN clienteId = "12345"
ASSIGN urlApi = "https://api.exemplo.com/clientes/{clienteId}"

ASSIGN proxy = GetRESTProxy()
proxy.ContentType = "application/json"
proxy.ProxyTimeoutSeconds = 10

ASSIGN resposta = proxy.MakeRestRequest(urlApi, "", "JSON", "GET")
ASSIGN statusHttp = proxy.StatusCode

IF statusHttp >= 200 & statusHttp < 300
{
  ASSIGN nomeCliente = resposta.nome.$value
  ASSIGN resultadoApi = "sucesso"
}
ELSE
{
  ASSIGN resultadoApi = "fallback"
}

TRACE "HTTP {statusHttp} | Resultado: {resultadoApi}" """,
                        "explanation": (
                            ("GetRESTProxy()", "Cria o objeto intermediário. Ainda não chama a API."),
                            ("ProxyTimeoutSeconds", "Define o limite de espera da chamada em segundos."),
                            ("MakeRestRequest(...)", "Executa a requisição usando URL, payload, formato da resposta e verbo."),
                            ("StatusCode", "Informa o status HTTP da última chamada feita por esse proxy."),
                            ("resposta.nome.$value", "Extrai o valor literal do campo nome retornado no JSON."),
                        ),
                        "result": "Uma resposta 2xx segue pelo tratamento de sucesso. Outros status deixam resultadoApi como fallback.",
                    },
                ),
            },
            {
                "title": "GetRESTProxy sem confusão",
                "body": "GetRESTProxy() apenas cria o intermediário. MakeRestRequest(url, payload, formato, verbo) executa a chamada. Depois, proxy.StatusCode e proxy.StatusDescription descrevem a última resposta do proxy.",
                "bullets": (
                    "ContentType padrão é application/x-www-form-urlencoded; ajuste para application/json ao enviar JSON.",
                    "ProxyTimeoutSeconds possui padrão de 10 segundos e deve refletir a experiência aceitável.",
                    "AddHeader adiciona cabeçalhos; ClearHeaders remove os cabeçalhos personalizados.",
                    "O retorno e objetos dinâmicos convertidos são limitados a 32 KB no contexto documentado.",
                ),
                "examples": (
                    {
                        "title": "Envio POST com payload JSON",
                        "context": "Código de uma ação SNIPPET",
                        "intro": "O objeto DYNAMIC organiza o corpo da requisição. A credencial representada por token deve vir de um mecanismo seguro.",
                        "code": """DYNAMIC pedido
ASSIGN pedido.clienteId = "12345"
ASSIGN pedido.assunto = "Segunda via"
ASSIGN payload = "{pedido.asjson()}"

ASSIGN proxy = GetRESTProxy()
proxy.ContentType = "application/json"
proxy.ProxyTimeoutSeconds = 10
proxy.AddHeader("Authorization", "Bearer {token}")

ASSIGN urlApi = "https://api.exemplo.com/solicitacoes"
ASSIGN resposta = proxy.MakeRestRequest(urlApi, payload, "JSON", "POST")

TRACE "HTTP {proxy.StatusCode}: {proxy.StatusDescription}" """,
                        "explanation": (
                            ("pedido.asjson()", "Converte o objeto em texto JSON para o corpo HTTP."),
                            ("ContentType", "Informa que o payload enviado está em JSON."),
                            ("AddHeader(...)", "Adiciona o cabeçalho de autenticação exigido pela API."),
                            ('"POST"', "Informa que a chamada enviará dados segundo o contrato do endpoint."),
                        ),
                        "result": "A API receberá um JSON com clienteId e assunto. O status deve ser validado antes de usar resposta.",
                        "tip": "Nunca substitua {token} por uma credencial fixa no código. Recupere o segredo pelo mecanismo seguro definido pela operação.",
                    },
                ),
                "warning": "__httpstatuscode e __httpstatusdescription pertencem à ação REST API. No objeto criado por GetRESTProxy(), use StatusCode e StatusDescription.",
            },
            {
                "title": "Credenciais e resiliência",
                "body": "Uma integração não está pronta apenas porque respondeu uma vez. Tokens devem ficar fora do código, logs não devem exibir segredos e o fluxo precisa continuar de maneira controlada quando o sistema externo falhar.",
                "steps": (
                    "Obtenha credenciais pelo mecanismo seguro adotado pela operação.",
                    "Defina timeout coerente e uma quantidade limitada de tentativas.",
                    "Valide status e estrutura antes de acessar campos da resposta.",
                    "Registre identificadores úteis sem gravar segredo ou dado pessoal.",
                    "Ofereça fallback, transferência ou mensagem clara ao cliente.",
                ),
            },
            {
                "title": "Banco e arquivos",
                "body": "DB Connector permite que ações do Studio executem operações em um banco por um serviço intermediário configurado. Arquivos ficam no armazenamento CXone e podem ser lidos, gravados, verificados ou removidos por ações específicas.",
                "bullets": (
                    "DB Connector exige instalação, conexão, grupo e logging configurados fora do script.",
                    "READFILE e WRITEFILE atendem armazenamento simples, não substituem um banco transacional.",
                    "Use caminhos absolutos quando suportados e nomes sem espaços.",
                    "Arquivos de áudio, gramáticas e outros recursos dependem de permissões e localização corretas.",
                ),
            },
        ),
    },
    {
        "id": "desktop-reuso",
        "number": "07",
        "title": "Subscripts e reutilização",
        "summary": "Divida fluxos grandes sem confundir continuação, retorno e execução paralela.",
        "outcome": "Você conseguirá escolher RUNSUB, RUNSCRIPT ou SPAWN e definir contratos claros de parâmetros e retorno.",
        "level": "Arquitetura",
        "duration": "18 min",
        "topics": "RUNSUB · RETURN · RUNSCRIPT · SPAWN · parâmetros",
        "objectives": (
            "Comparar as três formas de chamar outro script.",
            "Passar parâmetros e retornar dados com segurança.",
            "Evitar dependências quebradas e scripts monolíticos.",
        ),
        "sources": (
            ("RUNSUB", "https://help.nicecxone.com/pt-br/content/studio/actions/runsub/runsub.htm"),
            ("RUNSCRIPT", "https://help.nicecxone.com/pt-br/content/studio/actions/runscript/runscript.htm"),
            ("SPAWN", "https://help.nicecxone.com/pt-br/content/studio/actions/spawn/spawn.htm"),
            ("RETURN", "https://help.nicecxone.com/pt-br/content/studio/actions/return/return.htm"),
        ),
        "sections": (
            {
                "title": "Três comportamentos diferentes",
                "body": "RUNSUB chama um subscript e aguarda RETURN. RUNSCRIPT transfere a execução para outro script e não volta. SPAWN inicia outro script em paralelo e o chamador continua.",
                "terms": (
                    ("RUNSUB", "Chamar e voltar", "Use como sub-rotina quando o script principal precisa continuar depois."),
                    ("RETURN", "Devolver controle", "Finaliza o subscript e devolve um valor para ReturnVariable."),
                    ("RUNSCRIPT", "Continuar em outro script", "O script chamado vira a continuação; o chamador deixa de executar."),
                    ("SPAWN", "Executar em paralelo", "Cria outra execução e outro contactId; não retorna dados diretamente sem mecanismo adicional."),
                ),
            },
            {
                "title": "Regras comuns",
                "body": "Scripts chamados precisam estar ativos e válidos. Para RUNSUB e RUNSCRIPT, o script chamado deve ficar na mesma pasta do principal ou em uma subpasta, e o tipo de mídia deve ser compatível.",
                "bullets": (
                    "Todo subscript de RUNSUB precisa alcançar RETURN.",
                    "RUNSUB pode receber vários parâmetros, mas RETURN devolve um valor; agrupe múltiplos dados em JSON quando necessário.",
                    "RUNSCRIPT mantém o contactId e as variáveis existentes, porém não retorna ao chamador.",
                    "SPAWN recebe novo contactId e relaciona sua execução pelo masterId.",
                ),
            },
            {
                "title": "Contrato do subscript",
                "body": "Trate o subscript como uma função pública. Documente entradas, valores aceitos, retorno e possíveis falhas. O BEGIN do subscript recebe parâmetros e o RETURN encerra o contrato.",
                "steps": (
                    "Dê ao arquivo um nome que comunique a responsabilidade.",
                    "Liste parâmetros obrigatórios e valores padrão.",
                    "Valide entradas logo no início.",
                    "Mantenha uma única responsabilidade no subscript.",
                    "Converta objetos para JSON ou XML ao atravessar limites que aceitam apenas texto.",
                ),
                "examples": (
                    {
                        "title": "Devolver vários campos por um único RETURN",
                        "context": "SNIPPET no subscript + propriedades das ações",
                        "intro": "RUNSUB recebe um único ReturnVariable. Agrupe os campos em DYNAMIC, serialize e configure a ação RETURN para devolver o texto JSON.",
                        "code": """// Dentro do subscript
DYNAMIC retorno
ASSIGN retorno.sucesso = true
ASSIGN retorno.codigo = "CLIENTE_LOCALIZADO"
ASSIGN retorno.nome = "Manuela"
ASSIGN retornoJson = "{retorno.asjson()}"

// Na ação RETURN:
// ReturnValue = retornoJson

// Na ação RUNSUB do script principal:
// ReturnVariable = retornoSubscript""",
                        "explanation": (
                            ("retorno", "Agrupa os campos relacionados ao resultado do subscript."),
                            ("retornoJson", "Transforma o objeto em um único valor de texto."),
                            ("RETURN.ReturnValue", "Define qual valor o subscript devolverá."),
                            ("RUNSUB.ReturnVariable", "Define onde o script principal receberá esse valor."),
                        ),
                        "result": "Depois do RUNSUB, retornoSubscript conterá o JSON produzido pelo subscript.",
                    },
                    {
                        "title": "Reconstruir e usar o retorno no script principal",
                        "context": "Código de uma ação SNIPPET após RUNSUB",
                        "intro": "A variável configurada em ReturnVariable volta como texto. FROM reconstrói o objeto para acessar cada campo.",
                        "code": """DYNAMIC resultado FROM retornoSubscript

IF resultado.sucesso.$value = "true"
{
  ASSIGN nomeCliente = resultado.nome.$value
  ASSIGN proximaEtapa = "continuar"
}
ELSE
{
  ASSIGN proximaEtapa = "fallback"
}

TRACE "Etapa: {proximaEtapa}" """,
                        "explanation": (
                            ("FROM retornoSubscript", "Analisa o JSON recebido e recria os membros do objeto."),
                            ("$value", "Lê o valor literal de cada membro DYNAMIC."),
                            ("proximaEtapa", "Transforma o resultado técnico em uma decisão clara para o fluxo."),
                        ),
                        "result": "Quando sucesso for true, o script recuperará o nome e seguirá pela etapa continuar.",
                    },
                ),
            },
            {
                "title": "Quando modularizar",
                "body": "Separe lógica reutilizada, regras de horário, autenticação, consulta ou tratamento comum. Não fragmente cada ação em um arquivo diferente; o ganho deve ser legibilidade, teste ou reutilização real.",
                "note": "Um canvas menor não é automaticamente melhor. A navegação entre muitos arquivos também tem custo, então deixe o contrato visível em Notes, captions e documentação.",
            },
        ),
    },
    {
        "id": "desktop-testes",
        "number": "08",
        "title": "Testes, trace e troubleshooting",
        "summary": "Encontre o ponto exato da falha observando sintaxe, ações executadas, branches e valores das variáveis.",
        "outcome": "Você saberá validar scripts, depurar Snippets e conduzir troubleshooting com evidências em vez de tentativa e erro.",
        "level": "Qualidade",
        "duration": "24 min",
        "topics": "Syntax Check · simulação · Trace Output · debugger · erros",
        "objectives": (
            "Diferenciar warning, erro de compilação e erro de runtime.",
            "Ler o Trace Output e criar watch lists.",
            "Depurar um Snippet linha por linha.",
        ),
        "sources": (
            ("Testes", "https://help.nicecxone.com/pt-br/content/studio/testdebug/testdebugscripts.htm"),
            ("Depurar scripts", "https://help.nicecxone.com/pt-br/content/studio/testdebug/debugscripts.htm"),
            ("Depurar Snippets", "https://help.nicecxone.com/pt-br/content/studio/testdebug/debugsnippets.htm"),
            ("Troubleshooting", "https://help.nicecxone.com/pt-br/content/studio/troubleshooting/troubleshootstudio.htm"),
        ),
        "sections": (
            {
                "title": "O que é troubleshooting",
                "body": "Troubleshooting significa investigação e solução de problemas. O objetivo não é trocar configurações aleatoriamente, mas reproduzir a falha, coletar evidências, localizar a primeira divergência e confirmar a correção.",
                "steps": (
                    "Defina o comportamento esperado e o observado.",
                    "Reproduza com o menor cenário possível.",
                    "Valide sintaxe e propriedades.",
                    "Capture trace e identifique a primeira branch inesperada.",
                    "Compare variáveis antes e depois da ação.",
                    "Corrija uma causa por vez e repita o teste.",
                ),
            },
            {
                "title": "Syntax Check e Script Errors",
                "body": "O Desktop Studio verifica sintaxe ao salvar e também pelo menu Validation. Warnings permitem salvar, mas merecem revisão; errors impedem salvar ou executar. Algumas validações, como JSON inválido, podem aparecer em uma notificação separada.",
                "warning": "O trace executa a última versão salva. Se a alteração atual não foi salva, você pode investigar um comportamento diferente daquele que está vendo no canvas.",
            },
            {
                "title": "Como ler um trace",
                "body": "Trace Output mostra apenas as ações realmente executadas, em ordem. Ao selecionar uma linha, você vê propriedades, resultado e o estado das variáveis naquele instante.",
                "terms": (
                    ("Script Details", "Detalhes do script", "Ordem, horário, ação e resultado de cada etapa executada."),
                    ("Variables", "Variáveis", "Valores disponíveis no ponto selecionado do trace."),
                    ("Watch List", "Lista de observação", "Conjunto menor de variáveis acompanhado ao longo da execução."),
                    ("Contact ID", "Identificador do contato", "Chave usada para correlacionar a interação e seus registros."),
                    ("Result", "Resultado", "Branch ou efeito produzido pela ação."),
                ),
                "bullets": (
                    "Habilite globais, variáveis do sistema e membros privados apenas quando forem úteis.",
                    "Compare o valor que entrou na ação com o valor que saiu.",
                    "Capture a próxima instância para falhas reais ou use simulação em ambiente controlado.",
                    "Evite trace contínuo sem necessidade, pois ele gera muitos dados e pode expor informações.",
                ),
                "figure": {
                    "image": "nice-desktop-trace-output.png",
                    "alt": "Janela Trace Output do Desktop Studio mostrando ações executadas, propriedades, resultados e a lista de variáveis.",
                    "title": "Leitura visual do Trace Output",
                    "caption": "Leia a execução de cima para baixo. Selecione a primeira ação com resultado inesperado e compare suas propriedades com as variáveis disponíveis naquele instante.",
                    "source": "https://help.nicecxone.com/pt-br/content/studio/testdebug/debugscripts.htm",
                },
            },
            {
                "title": "Depurador de Snippet",
                "body": "O editor de SNIPPET permite verificar sintaxe, executar todo o código, definir breakpoint, avançar linha por linha e visualizar arrays e objetos DYNAMIC em árvore.",
                "bullets": (
                    "Use TRACE para imprimir valores no painel do depurador do Snippet.",
                    "Defina valores de teste para entradas que normalmente seriam preenchidas pelo script.",
                    "Observe a linha em que o valor deixa de ser o esperado.",
                    "Depois do teste isolado, valide novamente no fluxo completo.",
                ),
                "examples": (
                    {
                        "title": "Observar uma transformação passo a passo",
                        "context": "Código de teste no editor SNIPPET",
                        "intro": "TRACE ajuda a comparar entrada, transformação e saída enquanto o Snippet é executado no depurador.",
                        "code": """ASSIGN entrada = "  CLIENTE ATIVO  "
TRACE "1. Entrada: >{entrada}<"

ASSIGN semEspacos = entrada.trim()
TRACE "2. Sem espaços: >{semEspacos}<"

ASSIGN normalizado = semEspacos.lower()
TRACE "3. Normalizado: >{normalizado}<"

IF normalizado = "cliente ativo"
{
  ASSIGN statusValido = true
}
ELSE
{
  ASSIGN statusValido = false
}

TRACE "4. Status válido: {statusValido}" """,
                        "explanation": (
                            ("trim()", "Remove espaços no início e no fim."),
                            ("lower()", "Normaliza maiúsculas e minúsculas antes da comparação."),
                            ("TRACE", "Mostra o valor naquele ponto no painel de resultados do depurador."),
                            ("><", "Delimitadores visuais tornam espaços inesperados mais fáceis de perceber."),
                        ),
                        "result": "A sequência do TRACE mostrará onde o texto mudou e statusValido terminará como true.",
                    },
                ),
                "note": "TRACE do código Snippet é destinado ao depurador do editor e é ignorado fora desse contexto.",
            },
            {
                "title": "Problemas do aplicativo",
                "body": "Quando a falha está no Desktop Studio e não no script, registre versão, ambiente, horário e mensagem. Reabra abas pelo menu View, consulte Business Unit Configuration e use Clear Cache apenas quando o diagnóstico indicar problema local.",
                "bullets": (
                    "CefSharp é um componente usado pela interface; o menu Help oferece download manual quando necessário.",
                    "Problemas de login, atualização, proxy ou antivírus precisam envolver a equipe responsável pelo ambiente.",
                    "Antes de acionar suporte, guarde trace, contactId, script, versão e passos para reprodução.",
                ),
            },
        ),
    },
    {
        "id": "desktop-governanca",
        "number": "09",
        "title": "Gestão e boas práticas",
        "summary": "Mantenha scripts legíveis, recuperáveis e seguros com captions, histórico, bloqueio, comparação e revisão antes de produção.",
        "outcome": "Você conseguirá organizar mudanças, recuperar versões e aplicar uma checklist de qualidade adequada ao Desktop Studio.",
        "level": "Operação",
        "duration": "20 min",
        "topics": "captions · bloqueio · histórico · XML · segurança · revisão",
        "objectives": (
            "Aplicar padrões de legibilidade e tratamento de falha.",
            "Usar bloqueio, histórico e comparação de scripts.",
            "Preparar uma mudança para produção com evidências.",
        ),
        "sources": (
            ("Boas práticas", "https://help.nicecxone.com/pt-br/content/studio/guide/scriptingbestpractices.htm"),
            ("Gerenciar scripts", "https://help.nicecxone.com/pt-br/content/studio/fundamentals/managescripts.htm"),
            ("Segurança", "https://help.nicecxone.com/pt-br/content/studio/management/scriptsecurity.htm"),
        ),
        "sections": (
            {
                "title": "Legibilidade é parte do funcionamento",
                "body": "Um script será mantido por pessoas que não estavam presentes quando ele foi criado. Captions únicas, nomes descritivos, layout consistente e Notes explicando decisões reduzem erros futuros.",
                "bullets": (
                    "Use Caption para dizer o que a ação faz naquele contexto.",
                    "Use nomes significativos para variáveis e underscore em nomes de arquivo.",
                    "Prefira caminhos absolutos quando a ação aceitar.",
                    "Comente a intenção e a razão, não apenas repita a sintaxe.",
                    "Conecte Default e os caminhos de falha relevantes.",
                ),
            },
            {
                "title": "Bloqueio e trabalho em equipe",
                "body": "Quando script locking está habilitado, o bloqueio coloca o arquivo em edição e impede que outro usuário salve alterações concorrentes. Desbloquear devolve o script ao modo somente leitura.",
                "bullets": (
                    "Confirme quem está editando antes de sobrescrever um bloqueio.",
                    "Lock Override exige permissão e pode impedir que o outro usuário salve mudanças ainda não publicadas.",
                    "Ao terminar, salve e desbloqueie para não bloquear o trabalho da equipe.",
                    "Não confunda bloqueio com aprovação ou implantação.",
                ),
            },
            {
                "title": "Histórico, comparação e exportação",
                "body": "Cada salvamento pode gerar uma versão histórica, conforme a retenção configurada. Versões antigas abrem somente para leitura e devem ser salvas com outro nome para recuperação. A comparação verifica IDs, posições, propriedades, branches e captions.",
                "bullets": (
                    "A comparação usa Action ID; excluir e recriar uma ação gera outro ID e pode produzir diferenças adicionais.",
                    "Use histórico para entender quando um problema foi introduzido.",
                    "A exportação do Desktop Studio é XML e serve para a própria aplicação.",
                    "Não tente importar diretamente no Studio web um XML exportado pelo Desktop.",
                ),
            },
            {
                "title": "Checklist antes de produção",
                "body": "Uma mudança está pronta quando comportamento, falhas, dados e operação foram verificados, não apenas quando o caminho feliz funcionou.",
                "steps": (
                    "Confirme tipo de mídia, permissões, arquivos e dependências.",
                    "Resolva erros e revise todos os warnings.",
                    "Teste opções, timeouts, entradas inválidas e indisponibilidade externa.",
                    "Verifique redaction, logs, screen pops e dados salvos.",
                    "Compare com a versão anterior e registre o motivo da mudança.",
                    "Tenha versão recuperável e plano de retorno.",
                    "Monitore traces e indicadores após a publicação.",
                ),
            },
            {
                "title": "O que não pertence ao Desktop",
                "body": "A documentação atual também descreve recursos do Studio web, como novos workflows com estágios configuráveis e integrações específicas de controle de versão. Esses recursos não devem aparecer nesta trilha como funcionalidades do Desktop Studio.",
                "note": "Quando um procedimento oficial disser que se aplica somente a Studio, mantenha-o fora do passo a passo do Desktop e, se necessário, apresente-o apenas como diferença de plataforma.",
            },
        ),
    },
)
