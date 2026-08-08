# Síntese de estudo do NICE CXone Studio

Este documento transforma o catálogo oficial em um mapa editorial para futuras
expansões do FlowBase. Ele não substitui a referência da NICE.

## O modelo mental que deve orientar a trilha

1. **Um script representa um fluxo para um tipo de mídia.** Todo script começa
   com `BEGIN` e precisa alcançar uma ação de término. Um subscript também começa
   com `BEGIN`, mas normalmente devolve o controle ao script principal com
   `RETURN`.
2. **Ações executam tarefas e branches representam resultados.** Propriedades
   configuram a ação; conectores determinam qual caminho será seguido em casos
   como sucesso, erro, timeout ou ausência de resposta.
3. **SNIPPET complementa as ações.** Scripts simples podem ser montados apenas
   com ações. Regras mais complexas usam a linguagem Snippet, executada no lado
   do servidor, com variáveis, objetos dinâmicos, arrays, expressões, funções,
   decisões e loops.
4. **Dados possuem formato, origem e escopo.** É preciso ensinar variáveis
   comuns, globais, predefinidas e reservadas; objetos `DYNAMIC`; JSON; datas;
   números; arrays; formatação e redação de valores sensíveis.
5. **Prompts não são apenas arquivos de áudio.** A trilha deve distinguir áudio
   gravado, Text-to-Speech (TTS), Automatic Speech Recognition (ASR), sequências
   de prompt e gramáticas.
6. **Integrações precisam de estratégia.** Para REST e JSON, a ação REST API ou
   o Integration Hub deve ser apresentada antes de `GetRESTProxy()`. O proxy no
   `SNIPPET` continua relevante para cenários específicos, SOAP e XML, mas exige
   atenção a carga, timeout, tamanho de resposta, autenticação e fallback.
7. **Testar faz parte da construção.** A sequência correta é validar sintaxe,
   simular a interação, executar trace, observar ações e variáveis, depurar
   snippets e testar também os caminhos de erro.
8. **Publicar exige governança.** Bloqueio, histórico, comparação, permissões,
   redação de variáveis e estágios de desenvolvimento reduzem mudanças
   acidentais. Os estágios podem representar desenvolvimento, teste e produção,
   com promoção controlada entre eles.

## Studio web e Desktop Studio

- Os scripts salvos no CXone podem ser abertos nas duas aplicações.
- A exportação do Studio web usa JSON; a do Desktop Studio usa XML. Um arquivo
  exportado por uma aplicação não é convertido automaticamente pela outra.
- Nem toda ação pode ser editada nas duas interfaces. O conteúdo do FlowBase
  deve sempre indicar a qual aplicação uma instrução se aplica.
- As famílias `actions` e `actionscx` do catálogo devem ser comparadas antes de
  documentar propriedades ou branches de uma ação.

## Prioridade para futuras inclusões

### Prioridade 1: base operacional

- Anatomia de scripts, tipos de mídia, conectores, branches e eventos.
- Erros, warnings, validação de sintaxe, trace, simulação e watch lists.
- Tratamento de `Default`, `Error`, `Timeout` e respostas inesperadas.
- Diferença prática entre Studio web e Desktop Studio.

### Prioridade 2: dados e código

- Tipos de variável, arrays, objetos `DYNAMIC`, JSON e escopo.
- Variáveis predefinidas e reservadas.
- Funções internas, expressões, declarações, decisões e loops.
- Formatação de data, hora e número.
- Redação de variáveis e proteção de credenciais.

### Prioridade 3: experiências de voz

- Prompts, TTS, ASR e gramáticas.
- Coleta de dígitos, repetição, silêncio, entradas inválidas e confirmação.
- Transferência, fila, solicitação de agente e eventos de chamada.

### Prioridade 4: integrações

- Escolha entre REST API, Integration Hub e `GetRESTProxy()`.
- GET, POST, PUT, PATCH e DELETE.
- Headers, autenticação, payload, serialização, status HTTP e timeout.
- DB Connector, agentes virtuais e integrações com aplicações de agente.

### Prioridade 5: manutenção e escala

- Scripts principais, subscripts e reaproveitamento.
- Arquivos, pastas, prompts e scripts de exemplo.
- Histórico, comparação, bloqueio e ciclo de vida.
- Scripts digitais, mensagens avançadas e esquemas JSON TORM.

## Regras editoriais para o FlowBase

- Ensinar primeiro o objetivo e depois a sintaxe.
- Explicar siglas em inglês e em português na primeira ocorrência.
- Mostrar um caminho de sucesso e pelo menos um caminho de falha.
- Identificar claramente Studio web, Desktop Studio ou conteúdo comum.
- Não transformar a interface em uma lista de centenas de ações. Agrupar por
  tarefa e manter a referência completa no catálogo.
- Conferir a versão inglesa quando a página portuguesa estiver ausente ou
  apresentar aviso de tradução.
- Tratar a documentação oficial como fonte canônica para propriedades, branches,
  limites e comportamento em produção.

## Padrão visual dos códigos prontos

- Geradores de fluxo completo devem aplicar também as diretrizes internas de
  coordenadas registradas em `LAYOUT_GUIDELINES.md`.
- No gerador de MENU com CASE, o caminho principal deve permanecer horizontal e
  compacto; a árvore de rejeição fica acima e a árvore de silêncio abaixo.
- Destinos devem ser distribuídos verticalmente à direita do CASE e
  centralizados em relação à linha principal.
- No MENU sem CASE, as saídas numéricas precisam de um corredor exclusivo à
  direita do MENU. Contadores, IFs, mensagens de rejeição e silêncio ficam à
  esquerda ou na coluna do MENU; nunca entre o MENU e os destinos.
- Para cinco opções sem CASE, a referência validada usa `MENU = 848,384`,
  exceções nas colunas `592`, `720` e `848`, Script Points em `X = 1280` e
  destinos em `X = 1440`.
- As coordenadas podem mudar conforme o tamanho do fluxo, mas nenhuma conexão
  deve atravessar o corpo de outra action. Preservar as zonas funcionais é mais
  importante que reutilizar coordenadas de uma topologia diferente.
- Os destinos configuráveis do Menu Flexível são as tools `PLAY`, `REQAGENT`,
  `RUNSCRIPT` e `RUNSUB`. Manter essas nomenclaturas no formulário.
- Script Points usam captions sequenciais compactas: `SP001`, `SP002`, `SP003`
  e assim por diante, sem incluir o nome do setor.
- `setVars` inicializa `global:lista_sp = ""`. Cada Script Point criado como
  SNIPPET registra sua passagem com `global:lista_sp.append("SP001|")`,
  substituindo o número conforme a sequência.
- Todo valor registrado em `global:lista_sp` termina com `|`. O pipe funciona
  como separador e também deve permanecer depois do último Script Point.
- O envio opcional dos Script Points usa uma ilha `ONRELEASE → EMAIL`, abaixo
  do fluxo e sem conexão de entrada vinda das demais actions. Essa opção só é
  exibida quando os Script Points usam SNIPPET, pois esse é o modo em que o
  gerador garante o preenchimento local de `global:lista_sp`.
- Na action EMAIL, `MailServer` permanece `Automatic`, o endereço do remetente
  é composto com o domínio fixo `@niceincontact.com` e `ErrorMsgVar` permanece
  `ERRMSG`. Nome e endereço do remetente, destinatário e assunto são
  obrigatórios; CC é opcional.
- `setVars` cria `global:inicioChamadaFormatada` com
  `datefmt(global:inicioChamada, 'dd/MM/yyyy HH:mm:ss')`. O `Body` do EMAIL
  recebe o horário formatado e a trilha:
  `"Horário da chamada: {inicioChamadaFormatada} | Script Points: {lista_sp}"`.
- Toda action de destino gerada pelo Menu Flexível deve usar somente o nome da
  opção como caption. Isso vale para `PLAY`, `REQAGENT`, `RUNSCRIPT` e `RUNSUB`;
  não adicionar prefixos como `Play`, `ATH`, `RUNSCRIPT` ou `RUNSUB`.
- `RUNSCRIPT` transfere definitivamente a execução. `RUNSUB` aguarda o
  subscript alcançar `RETURN`. Ambos exigem um caminho de script válido no
  destino configurado.
- Campos condicionais devem ficar ocultos quando não se aplicarem. Exemplos:
  variável de CASE no modo DEFAULT/TIMEOUT, caminhos de RUNSUB no tratamento
  local e caminho de destino quando a tool escolhida for PLAY ou REQAGENT.
- A inclusão de SNIPPET ou RUNSUB como Script Point deve criar uma coluna
  intermediária, sem alterar o alinhamento vertical do destino.
- O layout deve se adaptar à quantidade de áreas sem gerar coordenadas negativas
  ou afastamentos que obriguem zoom-out excessivo.
- O próprio `Trata Menu` deve incrementar `global:tentativas_rej` e
  `global:tentativas_sil`. Os contadores são sempre globais para permanecerem
  disponíveis dentro de subscripts.
- No modo local, as rotas `rej` e `sil` devem passar por `maxREJ` e `maxSIL`. É
  proibido retornar diretamente ao MENU sem verificar o limite configurado.
- O caminho falso do IF toca a mensagem de orientação e retorna ao MENU. O
  verdadeiro toca a mensagem final e encerra em HANGUP.
- Como alternativa, o CASE pode chamar `Runsub REJ` e `Runsub SIL`. Nesse modo,
  o site deve entregar três COPYCOLAs: principal, subscript REJ e subscript SIL.
  O caminho sem estouro toca o áudio e usa RETURN; o estouro toca a finalização
  e usa HANGUP.

## Inicialização padrão dos mini-scripts

- O `setVars` do MENU com CASE não deve inicializar a variável de captura do
  MENU nem a variável avaliada pelo CASE. O Studio permite que ambas recebam
  valores diretamente nas actions que as utilizam.
- O bloco deve inicializar `global:audiosPath`, `global:caminho`, `ambiente`,
  `global:inicioChamada`, `global:tentativas_rej`, `global:tentativas_sil` e
  `global:lista_sp`.
- `global:inicioChamada` recebe `now` no começo do fluxo.
- Os valores de `global:audiosPath` e `global:caminho` são configuráveis e podem
  permanecer vazios durante a preparação do script.
- `ambiente` deve aceitar os valores `DEV` e `PRD`, iniciando em `DEV`.
- Caminhos de RUNSUB podem ser absolutos a partir da raiz do Studio, como
  `~\pasta\script`, ou interpolados com uma variável, como
  `{global:caminho}MarkScriptPoint`.

## Fontes estruturantes

- [Visão geral do Studio](https://help.nicecxone.com/content/studio/cxstudio.htm)
- [Fundamentos do Studio](https://help.nicecxone.com/content/studio/fundamentals/fundamentalscx.htm)
- [Guia de referência técnica](https://help.nicecxone.com/content/studio/guide/technicalguide.htm)
- [Testar e depurar scripts](https://help.nicecxone.com/content/studio/testdebug/testdebugscriptscx.htm)
- [Ciclo de vida de desenvolvimento](https://help.nicecxone.com/content/studio/management/devlifecyclemanagement.htm)
- [Chamadas de API pelo SNIPPET](https://help.nicecxone.com/content/studio/advanced/apis/apicallsfromsnippetaction.htm)
