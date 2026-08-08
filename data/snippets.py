# data/snippets.py

SNIPPET_COMMANDS = {
    "assign": {
        "name": "ASSIGN",
        "category": "Variáveis",
        "icon": "tabler-assign.svg",
        "shortDesc": "Declara e atribui um valor a uma variável no fluxo do script.",
        "description": "O comando ASSIGN é utilizado para instanciar variáveis e atribuir valores dentro do fluxo do script. Incluir a palavra-chave ASSIGN é opcional, porém altamente recomendado por se tornar uma boa prática para localização rápida via Advanced Search.",
        "syntax": 'ASSIGN nomeVariavel = "Conteudo"\nnomeVariavel = 123\nASSIGN dataVar = #"01/06/2026"',
        "observations": [
            "O uso do termo literal ASSIGN é opcional, mas serve para filtrar declarações diretas no Advanced Search.",
            "As variáveis são tipadas implicitamente pelo compilador do Studio no momento da execução.",
            "Por padrão, os dados são interpretados como string até que uma operação matemática force a inferência."
        ],
        "examples": [
            {
                "title": "Atribuição de texto convencional",
                "code": 'ASSIGN nomeVariavel = "Conteudo da Variavel"'
            }
        ]
    },
    "dynamic": {
        "name": "DYNAMIC",
        "category": "Variáveis",
        "icon": "tabler-dynamic.svg",
        "shortDesc": "Cria um objeto de dados dinâmico para estruturas complexas como JSON.",
        "description": "O comando DYNAMIC instancia um objeto dinâmico no Studio, permitindo criar estruturas hierárquicas de dados semelhantes a JSON. Essencial para interações com APIs REST e manipulação de payloads complexos.",
        "syntax": "DYNAMIC nomeObjeto\nASSIGN nomeObjeto.propriedade = \"valor\"\nASSIGN nomeObjeto.lista[1].subProp = \"item\"",
        "observations": [
            "Objetos DYNAMIC podem ser serializados para JSON usando a função .asjson().",
            "Arrays dentro de objetos dinâmicos começam no índice 1, não em 0.",
            "Ideal para construir payloads de requisições REST e processar respostas de APIs."
        ],
        "examples": [
            {
                "title": "Criação de objeto dinâmico com membros",
                "code": 'DYNAMIC cliente\nASSIGN cliente.nome = "João Silva"\nASSIGN cliente.cpf = "123.456.789-00"\nASSIGN cliente.ativo = "true"'
            }
        ]
    },
        "chamar_API": {
        "name": "Chamar API",
        "category": "Variáveis",
        "icon": "tabler-api.svg",
        "shortDesc": "Realiza requisições HTTP para APIs externas via GetRESTProxy.",
        "description_tech": "Realiza requisições HTTP (como GET ou POST) para sistemas externos. Ele envia e recebe dados estruturados (geralmente em formato JSON), permitindo que o seu script consulte bancos de dados, CRMs ou envie informações para outros serviços web.",
        "description_didactic": "Pense nesta ação como um mensageiro terceirizado. Ele sai da sua URA, vai até o sistema de outra empresa (como os Correios ou um Banco), faz uma pergunta (como 'Qual é o status deste pedido?') e volta rapidamente trazendo a resposta exata para você informar ao cliente.",
        "image_example": "api_proxy_canvas.png",
        "practice_intro": "Uma chamada de API tem quatro momentos: preparar o pedido, entregá-lo ao proxy, aguardar o sistema externo e interpretar a resposta. Você não precisa decorar o código inteiro; primeiro identifique quem envia, para onde envia, o que envia e qual resposta voltou.",
        "practice_flow": [
            {
                "title": "O Studio prepara",
                "text": "O SNIPPET monta a URL, os dados e as configurações da requisição."
            },
            {
                "title": "O proxy transporta",
                "text": "O objeto criado por GetRESTProxy() faz a comunicação HTTP em nome do script."
            },
            {
                "title": "A API processa",
                "text": "O sistema externo recebe o pedido, executa sua regra e devolve uma resposta."
            },
            {
                "title": "O Studio interpreta",
                "text": "MakeRestRequest() converte o JSON retornado em um objeto cujos campos podem ser lidos."
            }
        ],
        "practice_terms": [
            {
                "term": "API",
                "meaning": "Application Programming Interface",
                "text": "É uma porta de comunicação com outro sistema. Ela define quais pedidos podem ser feitos e como responderá."
            },
            {
                "term": "REST",
                "meaning": "Representational State Transfer",
                "text": "É um estilo comum de API que usa endereços HTTP e verbos como GET, POST, PUT e DELETE."
            },
            {
                "term": "Proxy",
                "meaning": "Intermediário da comunicação",
                "text": "É o mensageiro entre o script e a internet. O Studio entrega a requisição ao proxy, e o proxy conversa com a API externa."
            },
            {
                "term": "GetRESTProxy()",
                "meaning": "Obter o proxy REST",
                "text": "Cria e devolve o objeto proxy. Essa função apenas prepara o mensageiro; a chamada só acontece quando MakeRestRequest() é executado."
            },
            {
                "term": "Endpoint / URL",
                "meaning": "Endereço do recurso",
                "text": "Indica exatamente onde o pedido será enviado. Na consulta de CEP, a URL contém o CEP que será pesquisado."
            },
            {
                "term": "Verbo HTTP",
                "meaning": "A intenção do pedido",
                "text": "GET normalmente consulta; POST envia ou cria; PUT atualiza por completo; PATCH altera uma parte; DELETE remove."
            },
            {
                "term": "ContentType",
                "meaning": "Formato do conteúdo enviado",
                "text": "Informa à API qual é o formato do corpo da requisição. Para enviar JSON, use application/json."
            },
            {
                "term": "Payload / body",
                "meaning": "Corpo da requisição",
                "text": "São os dados enviados à API. Em um GET geralmente fica vazio; em POST ou PUT costuma conter um JSON."
            },
            {
                "term": "JSON",
                "meaning": "JavaScript Object Notation",
                "text": "Formato de texto estruturado usado para trocar dados, como nome, CPF ou endereço, entre sistemas."
            },
            {
                "term": "Resposta",
                "meaning": "Retorno da API",
                "text": "É o conteúdo devolvido. Quando o retorno é JSON, o Studio permite acessar campos como resposta.localidade."
            }
        ],
        "request_parameters": [
            {
                "position": "1",
                "name": "urlApi",
                "text": "Para onde enviar. Deve conter o endpoint completo, incluindo parâmetros necessários."
            },
            {
                "position": "2",
                "name": "payload",
                "text": "O que enviar no corpo. Use uma string vazia em um GET sem corpo."
            },
            {
                "position": "3",
                "name": "\"JSON\"",
                "text": "Qual formato aceitar e como interpretar a resposta. JSON faz o retorno virar um objeto dinâmico."
            },
            {
                "position": "4",
                "name": "\"GET\"",
                "text": "Qual operação realizar. Troque pelo verbo exigido na documentação da API."
            }
        ],
        "observations": [
            "Com GetRESTProxy(), consulte proxy.StatusCode e proxy.StatusDescription depois de MakeRestRequest(). As variáveis __httpstatuscode e __httpstatusdescription são usadas pela ação REST API, não pelo objeto proxy.",
            "Códigos de 200 a 299 normalmente indicam sucesso; 400 a 499 apontam problema no pedido ou na autenticação; 500 a 599 indicam falha no servidor externo. O código -1 sinaliza um erro interno no processamento da resposta.",
            "Para enviar um objeto DYNAMIC, converta-o em texto JSON com .asjson() antes de passá-lo como payload.",
            "ContentType descreve o corpo enviado. O terceiro parâmetro de MakeRestRequest() informa o formato aceito e seleciona o interpretador da resposta.",
            "O tempo limite padrão do proxy é 10 segundos e pode ser ajustado em ProxyTimeoutSeconds. Sempre planeje um caminho alternativo para timeout, indisponibilidade ou resposta inválida.",
            "Nunca escreva senhas, tokens ou chaves diretamente no código. Use o mecanismo seguro adotado pela sua operação e envie a credencial com AddHeader() quando a API exigir.",
            "A plataforma limita a resposta das chamadas pelo REST proxy a 32 KB. Para novas integrações REST/JSON, principalmente sob maior carga, a NICE recomenda a ação REST API ou o Integration Hub em vez de chamadas pelo SNIPPET."
        ],
        "examples": [
            {
                "title": "Consulta GET: localizar um endereço pelo CEP",
                "intro": "Neste exemplo, o script somente consulta dados. Por isso o verbo é GET e o payload fica vazio.",
                "code": """
// 1. Cria o intermediário que conversará com a API
ASSIGN proxy = GetRESTProxy()

// 2. Define configurações da comunicação
proxy.ContentType = "application/json"
proxy.ProxyTimeoutSeconds = "10"

// 3. Monta o endereço que será consultado
ASSIGN cepCliente = "01001000"
ASSIGN urlApi = "https://viacep.com.br/ws/{cepCliente}/json/"

// 4. Envia: URL, corpo vazio, retorno em JSON e verbo GET
ASSIGN resposta = proxy.MakeRestRequest(urlApi, "", "JSON", "GET")

// 5. Guarda informações técnicas sobre o resultado
ASSIGN status = proxy.StatusCode
ASSIGN detalheStatus = proxy.StatusDescription

// 6. Lê campos do JSON que voltou
ASSIGN rua = "{resposta.logradouro}"
ASSIGN bairro = "{resposta.bairro}"
ASSIGN cidade = "{resposta.localidade}"

// 7. Exibe tudo no Trace para validar durante o teste
TRACE "HTTP {status}: {detalheStatus}"
TRACE "Rua: {rua} | Bairro: {bairro} | Cidade: {cidade}"
""",
                "steps": [
                    {
                        "code": "ASSIGN proxy = GetRESTProxy()",
                        "text": "Cria o objeto que sabe fazer requisições HTTP. Ainda não houve contato com a API."
                    },
                    {
                        "code": "proxy.ContentType",
                        "text": "Configura o formato do conteúdo enviado. Neste GET não existe corpo, mas a configuração seria essencial ao enviar JSON."
                    },
                    {
                        "code": "proxy.ProxyTimeoutSeconds",
                        "text": "Define por quantos segundos o script aguardará. Não significa que a API levará 10 segundos; é apenas o limite de espera."
                    },
                    {
                        "code": "urlApi",
                        "text": "Junta o endpoint com o valor variável do CEP. As chaves inserem o conteúdo de cepCliente na URL."
                    },
                    {
                        "code": "MakeRestRequest(...)",
                        "text": "É a linha que realmente sai do Studio, chama a API e espera o retorno."
                    },
                    {
                        "code": "resposta.localidade",
                        "text": "Acessa o campo localidade do JSON devolvido. Se a estrutura da API mudar, este caminho também precisa mudar."
                    },
                    {
                        "code": "proxy.StatusCode",
                        "text": "Mostra o resultado HTTP da última chamada feita por esse proxy, por exemplo 200 para uma consulta atendida."
                    },
                    {
                        "code": "TRACE",
                        "text": "Registra valores durante o teste. Ele ajuda a investigar a chamada, mas não fala nada para o cliente."
                    }
                ]
            },
            {
                "title": "Envio POST: mandar um objeto JSON",
                "intro": "Aqui existe um corpo: o objeto DYNAMIC é transformado em JSON, e um token já obtido pela operação é enviado no cabeçalho.",
                "code": """
// Dados que serão enviados
DYNAMIC pedido
ASSIGN pedido.clienteId = "12345"
ASSIGN pedido.assunto = "Segunda via"
ASSIGN payload = "{pedido.asjson()}"

// Configuração da chamada
ASSIGN proxy = GetRESTProxy()
proxy.ContentType = "application/json"
proxy.ProxyTimeoutSeconds = "10"
proxy.AddHeader("Authorization", "Bearer {token}")

// Envio do JSON por POST
ASSIGN urlApi = "https://api.exemplo.com/solicitacoes"
ASSIGN resposta = proxy.MakeRestRequest(urlApi, payload, "JSON", "POST")

TRACE "HTTP {proxy.StatusCode}: {proxy.StatusDescription}"
""",
                "steps": [
                    {
                        "code": "DYNAMIC pedido",
                        "text": "Cria um objeto com campos organizados, em vez de montar um texto JSON manualmente."
                    },
                    {
                        "code": "pedido.asjson()",
                        "text": "Serializa o objeto: converte sua estrutura para o texto JSON que pode viajar no corpo HTTP."
                    },
                    {
                        "code": "AddHeader(...)",
                        "text": "Inclui um cabeçalho extra. Authorization identifica a requisição; token deve vir de uma fonte segura, nunca ficar gravado no exemplo."
                    },
                    {
                        "code": "\"POST\"",
                        "text": "Informa que a intenção é enviar ou criar dados. O significado exato depende do contrato da API."
                    }
                ]
            }
        ]
    },
    "global": {
        "name": "GLOBAL",
        "category": "Variáveis",
        "icon": "tabler-global.svg",
        "shortDesc": "Declara uma variável de escopo global para tráfego bidirecional de dados entre scripts pais e sub-scripts.",
        "description_tech": "O prefixo 'global:' atua como um modificador de escopo de memória. Por padrão, variáveis criadas em um sub-script (invocado por RUNSUB) possuem escopo local e são destruídas da memória no momento em que a Ação RETURN é executada. Ao instanciar ou referenciar uma variável usando 'global:', seu estado é persistido e compartilhado automaticamente de volta com o script pai (originating script). Além disso, todas as variáveis nativas do script pai entram no sub-script em escopo global, exigindo o uso deste prefixo para serem lidas corretamente no filho.",
        "description_didactic": "O termo 'Global' significa que a variável pertence ao 'mundo todo' do seu projeto, e não apenas àquela salinha fechada. Imagine que o seu script principal e o seu sub-script são salas diferentes. Se você cria uma anotação comum na sala 2, ela vai para o lixo quando você sai de lá. Mas se você carimbar essa anotação com a palavra 'global:', você avisa ao sistema: 'Guarde isso na minha mochila, pois eu vou precisar levar essa anotação de volta para a sala 1 comigo!'.",
        "syntax": 'ASSIGN global:nomeDaVariavel = "Conteudo"\nASSIGN variavelLocal = "{global:variavelDoPai}"',
        "observations": [
            "REGRA DE SINTAXE: Não pode haver espaço entre os dois pontos (:) e o nome da variável. O formato correto é 'global:variavel', e NUNCA 'global: variavel'.",
            "Não é necessário (nem recomendado) usar o prefixo global no script pai. Ele deve ser usado primariamente dentro dos sub-scripts para sinalizar quais dados devem 'voltar' na viagem.",
            "Quando um script pai chama um sub-script, as variáveis do pai chegam lá com o escopo global. Portanto, para ler a variável 'ANI' (telefone do cliente) dentro do sub-script, você precisa usar '{global:ANI}'.",
            "Se você precisar ocultar (Redact) uma variável global nos logs por segurança, você deve digitar o 'global:' antes do nome dela no painel de Variable Redaction do Studio."
        ],
        "examples": [
            {
                "title": "Retornando um valor do sub-script para o pai",
                "code": '// Dentro do sub-script, garantimos que o valor volte ao script original\nASSIGN global:clienteAutenticado = "true"\nASSIGN global:tokenAcesso = "98765xyz"'
            },
            {
                "title": "Acessando uma variável que veio do script principal",
                "code": '// O script pai enviou a variável "cpfCliente", então lemos ela com o prefixo global\nASSIGN cpfFormatado = "{global:cpfCliente}"\nTRACE "O CPF recebido do pai foi: {cpfFormatado}"'
            }
        ]
    },
    "if": {
        "name": "IF / ELSE",
        "category": "Condicionais",
        "icon": "⑂",
        "shortDesc": "Avalia uma expressão booleana e executa blocos de código condicionalmente.",
        "description": "O IF avalia uma expressão e, se verdadeira, executa o bloco de código correspondente. O ELSE (opcional) define o que executar quando a expressão é falsa. Pode-se aninhar IFs para múltiplas condições.",
        "syntax": "IF <expressao>\n{\n  // código se verdadeiro\n}\nELSE\n{\n  // código se falso\n}",
        "observations": [
            "Operadores booleanos: = != > >= < <= & |",
            "Comparações de strings são sensíveis a maiúsculas/minúsculas.",
            "O Studio não suporta mais de um ELSE por IF, mas permite aninhamento."
        ],
        "examples": [
            {
                "title": "Comparação numérica com ELSE",
                "code": 'IF tentativas > 3\n{\n  ASSIGN bloqueado = "true"\n}\nELSE\n{\n  ASSIGN bloqueado = "false"\n}'
            }
        ]
    },
    "switch": {
        "name": "SWITCH",
        "category": "Condicionais",
        "icon": "⇄",
        "shortDesc": "Compara o valor de uma variável com CASEs literais definidos.",
        "description": "O SWITCH avalia o valor de uma variável e o compara com cada CASE literal definido. Quando há correspondência, executa o bloco do CASE. O DEFAULT executa se nenhum CASE corresponder.",
        "syntax": "SWITCH variavel\n{\n  CASE \"valor1\" { // ação }\n  CASE \"valor2\" { // ação }\n  DEFAULT { // fallback }\n}",
        "observations": [
            "SWITCH só avalia variáveis, nunca expressões complexas.",
            "Todos os CASEs devem ter o mesmo tipo de literal (string, número ou data).",
            "Case fall-through é suportado: múltiplos CASEs podem compartilhar um único bloco."
        ],
        "examples": [
            {
                "title": "Roteamento por código de área",
                "code": 'SWITCH codigoArea\n{\n  CASE "011" { ASSIGN estado = "São Paulo" }\n  CASE "021" { ASSIGN estado = "Rio de Janeiro" }\n  DEFAULT { ASSIGN estado = "Desconhecido" }\n}'
            }
        ]
    },
    "select": {
        "name": "SELECT",
        "category": "Condicionais",
        "icon": "≡",
        "shortDesc": "Executa o primeiro CASE cuja expressão avaliar como verdadeira.",
        "description": "O SELECT percorre cada CASE de cima para baixo e executa o primeiro cuja expressão booleana for verdadeira. Diferente do SWITCH, o SELECT avalia expressões, não apenas valores literais.",
        "syntax": "SELECT\n{\n  CASE expressao1 { // ação }\n  CASE expressao2 { // ação }\n  DEFAULT { // fallback }\n}",
        "observations": [
            "Diferente do SWITCH, o SELECT aceita expressões booleanas em cada CASE.",
            "Apenas o primeiro CASE verdadeiro é executado; os demais são ignorados.",
            "O DEFAULT é opcional e deve ser o último CASE da estrutura."
        ],
        "examples": [
            {
                "title": "Seleção por faixa de valores",
                "code": 'SELECT\n{\n  CASE score >= 90 { ASSIGN conceito = "A" }\n  CASE score >= 70 { ASSIGN conceito = "B" }\n  CASE score >= 50 { ASSIGN conceito = "C" }\n  DEFAULT { ASSIGN conceito = "F" }\n}'
            }
        ]
    },
    "for": {
        "name": "FOR",
        "category": "Loops",
        "icon": "↻",
        "shortDesc": "Repete um bloco de código um número específico de vezes.",
        "description": "O loop FOR repete o bloco de código para cada valor inteiro no intervalo de início até fim. O iterador é atualizado automaticamente. Suporta tanto incremento quanto decremento.",
        "syntax": "FOR i = 1 TO totalItens\n{\n  // código repetido\n}",
        "observations": [
            "O valor inicial e final são avaliados uma única vez, no início do loop.",
            "Se o valor final for menor que o inicial, o loop decrementa automaticamente.",
            "Use BREAK para sair do loop antecipadamente."
        ],
        "examples": [
            {
                "title": "Iteração sobre array de nomes",
                "code": 'ASSIGN nomes = "Ana|Bruno|Carla"\nFOR i = 1 TO nomes.count\n{\n  TRACE "{nomes[i]}"\n}'
            }
        ]
    },
    "foreach": {
        "name": "FOREACH",
        "category": "Loops",
        "icon": "⟳",
        "shortDesc": "Itera sobre cada elemento de um array automaticamente.",
        "description": "O FOREACH percorre cada elemento de um array de strings ou objeto dinâmico, atribuindo o valor atual à variável iteradora. É mais idiomático que o FOR para percorrer arrays.",
        "syntax": "FOREACH elemento IN arrayNome\n{\n  // usa 'elemento'\n}",
        "observations": [
            "Funciona nativamente com arrays pipe-delimitados e objetos DYNAMIC.",
            "A variável iteradora é atualizada automaticamente com o valor do elemento atual em cada ciclo.",
            "Use BREAK para interromper a iteração antes do fim do array."
        ],
        "examples": [
            {
                "title": "Percorrer lista de produtos",
                "code": 'ASSIGN produtos = "Pneu|Freio|Capacete"\nFOREACH item IN produtos\n{\n  TRACE "Produto: {item}"\n}'
            }
        ]
    },
    "repeat": {
        "name": "REPEAT",
        "category": "Loops",
        "icon": "⤾",
        "shortDesc": "Executa um bloco de código um número fixo de vezes.",
        "description": "O REPEAT executa o bloco de código exatamente o número de vezes especificado pela expressão. É mais simples que o FOR quando não é necessário um iterador explícito.",
        "syntax": "REPEAT <expressao>\n{\n  // código\n}",
        "observations": [
            "A expressão deve avaliar para um inteiro positivo ou zero.",
            "Não expõe um iterador automático; use uma variável manual se precisar do índice.",
            "Suporta BREAK para saída antecipada."
        ],
        "examples": [
            {
                "title": "Gerar número de telefone aleatório",
                "code": "REPEAT 9\n{\n  phone = \"{phone}{random(10)}\"\n}"
            }
        ]
    }
}
