# data/actions.py

ACTION_COMMANDS = {
    "menu": {
            "name": "MENU",
            "category": "Ações / Actions",
            "icon": "menuicon.png",
            "audio": "transcricao_menu.mp3",
            "shortDesc": "Cria uma árvore de decisão auditiva (IVR) para escolha do usuário e armazena o dígito pressionado.",
            "description_tech": "Cria uma URA (Unidade de Resposta Audível) interativa. Ela reproduz um áudio ou texto sintetizado (TTS) e aguarda o cliente digitar uma opção numérica no telefone (DTMF). O dígito capturado é armazenado automaticamente em uma variável de retorno, que por padrão se chama MRES, mas pode ser renomeada. Em mensagens estáticas, arquivos gravados podem oferecer maior controle de pronúncia e entonação.",
            "description_didactic": "O termo 'Menu' significa literalmente um 'cardápio' de opções. Funciona como o menu de um caixa eletrônico: o sistema apresenta as alternativas e você aperta um botão para indicar o que quer. Assim que você digita, o sistema guarda a resposta em uma variável, chamada MRES por padrão. Áudios gravados costumam ser escolhidos quando a equipe precisa controlar cuidadosamente a pronúncia e a identidade sonora.",
            "image_example": "menu_canvas.png",
            "observations": [
                "CAPTURA DE DADOS: A Tool recebe e armazena o valor digitado pelo cliente na variável de destino. O nome padrão dessa variável é 'MRES', mas você pode alterá-lo nas propriedades da Ação.",
                "REGRA DE SINTAXE (ÁUDIOS): Para tocar um arquivo de áudio real, você deve preencher a propriedade 'Sequence' com o caminho do arquivo. A melhor prática de mercado é usar uma variável para o diretório base. Exemplo: \"{caminho_dos_audios}NomeDoAudio.wav\".",
                "Geralmente associado a propriedades de timeout de redigitação (Timeout de cerca de 5 segundos é o padrão).",
                "As pernas de saída ligam-se aos ramais de atendimento (Cases) correspondentes aos números digitados."
            ]
        },
    "play": {
        "name": "PLAY",
        "category": "Ações / Actions",
        "icon": "playicon.png",
        "audio": "transcricao_play.mp3",
        "shortDesc": "Reproduz um arquivo de áudio ou texto sintetizado (TTS) para o cliente.",
        "description_tech": "Reproduz um arquivo de áudio físico, como um .wav, ou lê um texto usando um motor de Text-to-Speech (TTS). Arquivos gravados são adequados para mensagens estáticas que exigem controle de fluidez e pronúncia; TTS é útil quando o conteúdo precisa ser dinâmico.",
        "description_didactic": "O termo 'Play' significa 'reproduzir' ou 'tocar'. É como apertar o play em um reprodutor: a ação toca uma mensagem para o cliente escutar, sem pedir nenhuma digitação. A mensagem pode vir de um arquivo gravado ou ser criada por síntese de voz.",
        "image_example": "play_canvas.png",
        "observations": [
            "REGRA DE SINTAXE 1 (ÁUDIOS FÍSICOS): Para reproduzir um .wav, insira o caminho na propriedade 'Sequence' usando variáveis de diretório. Exemplo: \"{audiosPath}mensagem_boas_vindas.wav\".",
            "REGRA DE SINTAXE 2 (VOZ ROBÔ/TTS): Se for usar leitura de texto (mesmo sendo raro em produção), a propriedade 'Sequence' deve obrigatoriamente começar com o símbolo '%'. Exemplo: \"%Olá, bem-vindo\".",
            "O fluxo de execução do script pausa nesta Ação e aguarda a finalização total do áudio antes de seguir para a próxima etapa."
        ]
    },
    "voiceparams": {
                "name": "VOICEPARAMS",
                "category": "Ações / Actions",
                "icon": "voiceparamsicon.png",
                "audio": "transcricao_voiceparams.mp3",
                "shortDesc": "Configura o idioma, a voz e a velocidade para conversão de texto em fala (TTS) e reconhecimento de voz (ASR).",
                "description_tech": "Define os parâmetros do motor nativo de Text-to-Speech (TTS) e Automatic Speech Recognition (ASR) do Studio. É especialmente útil em mensagens dinâmicas; para conteúdo estático, a equipe pode optar por arquivos gravados quando precisar de controle preciso da locução.",
                "description_didactic": "O termo 'Voice Params' significa 'Parâmetros de Voz'. É como configurar o locutor virtual da sua URA, definindo idioma, voz e velocidade. A síntese ajuda em testes e conteúdos dinâmicos, embora nomes e termos específicos possam exigir ajustes de pronúncia.",
                "image_example": "voiceparams_canvas.png",
                "observations": [
                    "REGRA DE SINTAXE (MUITO IMPORTANTE): Para que a leitura TTS realmente funcione na Ação PLAY, o texto dentro da propriedade 'Sequence' deve obrigatoriamente começar com o símbolo '%'. Exemplo: \"%Testando voz TTS\". Se você esquecer o %, o Studio tentará procurar um arquivo .wav com esse nome e a reprodução falhará.",
                    "Deve ser posicionado estrategicamente no início do fluxo, antes de qualquer Ação que reproduza textos em voz alta.",
                    "Pode ser utilizado múltiplas vezes no mesmo script se você precisar alternar as vozes (por exemplo, trocar de uma voz feminina para uma masculina em um menu específico).",
                    "Configura exclusivamente os motores nativos da plataforma NiCE CXone. Para utilizar serviços de voz cognitivos de terceiros (como Google, Amazon ou Azure), deve-se utilizar a ação CLOUD TTS."
                ]
            },
    "end": {
        "name": "END",
        "category": "Ações / Actions",
        "icon": "endicon.png",
        "audio": "transcricao_end.mp3",
        "shortDesc": "Encerra a execução lógica de um script e invoca o evento ONRELEASE.",
        "description_tech": "Finaliza toda a execução da árvore lógica do script atual. Diferente do Hangup (que força a derrubada da linha telefônica), o End interrompe de fato o fluxo do processamento interno do motor do Studio e invoca automaticamente o evento global de OnRelease.",
        "description_didactic": "É como o grito de 'Corta!' de um diretor de cinema. Ele diz ao sistema que o roteiro lógico que estava sendo seguido até ali acabou, não há mais caminhos ou placas visuais a serem lidas, e os trabalhos naquele fluxo podem ser encerrados.",
        "image_example": "end_canvas.png",
        "observations": [
            "Subscripts: Se usado dentro de um subscript, o END encerrará tanto o subscript quanto o script principal. (Para finalizar apenas o subscript e voltar ao pai, use RETURN).",
            "Invoca automaticamente o tratador ONRELEASE. Portanto, nunca coloque um bloco END ligado após a ação ONRELEASE.",
            "Para chamadas Inbound de voz ativas, prefira usar o HANGUP. O END é útil em scripts Outbound antes do nó PLACECALL ser executado.",
            "Evite e a ação STOP: A ação STOP pausa o fluxo mas deixa o contato preso na memória do servidor. Use sempre END, HANGUP ou EXIT para finalizar."
        ]
    },
    "onrelease": {
        "name": "ONRELEASE",
        "category": "Ações / Actions",
        "icon": "onreleaseicon.png",
        "audio": "transcricao_onrelease.mp3",
        "shortDesc": "Processa eventos e executa lógicas de back-end após o encerramento da interação.",
        "description_tech": "É um gatilho de sistema acionado instantaneamente quando a chamada é encerrada (pelo cliente ou por um Hangup). Ele serve para processar lógicas de pós-atendimento, como enviar e-mails de confirmação, gravar logs ou atualizar bancos de dados, utilizando uma porta secundária sem prender o canal de voz.",
        "description_didactic": "Pense no OnRelease como a equipe do restaurante limpando a mesa e fechando a conta no sistema depois que o cliente já foi embora. O cliente já desligou e não está mais lá esperando, mas o sistema ainda precisa de uns segundos nos bastidores para organizar os dados daquela visita.",
        "image_example": "onrelease_canvas.png",
        "observations": [
            "É permitido existir apenas um bloco ONRELEASE por script.",
            "Ações de mídia (como PLAY, MENU, RECORD) e navegações (RUNSUB, RUNSCRIPT) são estritamente proibidas após o ONRELEASE.",
            "As variáveis de sistema _CALLRESULT e _CAUSECODE são preenchidas automaticamente para indicar o motivo da desconexão.",
            "O processamento pós-chamada utiliza uma porta paralela ('Other port') para não prender a porta de Voz original."
        ]
    },
    "hangup": {
        "name": "HANGUP",
        "category": "Ações / Actions",
        "icon": "hangupicon.png",
        "audio": "transcricao_hangup.mp3",
        "shortDesc": "Encerra imediatamente a interação ou chamada telefônica corrente.",
        "description_tech": "Encerra ativamente a conexão de voz ou interação digital com o cliente. Ele emite um sinal de desconexão para o sistema, derrubando a chamada imediatamente e liberando a porta de telefonia para o próximo atendimento.",
        "description_didactic": "É literalmente colocar o telefone no gancho. Quando o atendimento de uma URA é concluído e não há mais nada a ser dito ou feito com o cliente na linha, essa ação corta a ligação ativamente para evitar que o cliente fique 'pendurado' no silêncio.",
        "image_example": "hangup_canvas.png",
        "observations": [
            "Deve ser colocado estrategicamente no fim de rotas de erro ou conclusão de autosserviço.",
            "Garante a derrubada segura da linha para evitar tarifação desnecessária de canais.",
            "Nenhum comando pós-HANGUP será processado na chamada ativa."
        ]
    },
    "loop": {
        "name": "LOOP",
        "category": "Ações / Actions",
        "icon": "loopicon.png",
        "audio": "transcricao_loop.mp3",
        "shortDesc": "Controla ciclos de repetição de um bloco de ações diretamente no Canvas.",
        "description_tech": "Cria um laço de repetição diretamente no desenho do fluxo visual (Canvas). Você define o número máximo de iterações, e a ação decide automaticamente se o fluxo deve continuar repetindo o caminho pela perna 'Loop' ou se deve sair pela perna 'Finished' caso o limite seja atingido.",
        "description_didactic": "É como a catraca de um pedágio quando dá erro no cartão. Você tenta passar, dá erro e o sistema pede para tentar de novo. Ele vai contar as suas repetições; se você errar 3 vezes (o limite do Loop), ele fecha e te manda por uma rota diferente de cancelamento.",
        "image_example": "loop_canvas.png",
        "observations": [
            "Essencial para criar tentativas de redigitação em menus ou reexecução de buscas em APIs.",
            "Possui duas pernas de saída principais: Loop (enquanto continua repetindo) e Finished (quando encerra o ciclo).",
            "Evita que o script entre em loops infinitos que travam a execução do canal."
        ]
    },
    "snippet": {
        "name": "SNIPPET",
        "category": "Ações / Actions",
        "icon": "snippeticon.png",
        "audio": "transcricao_snippet.mp3",
        "shortDesc": "Executa um bloco de código customizado usando a linguagem de script do Studio.",
        "description_tech": "Permite escrever códigos customizados em texto dentro do fluxo visual. É usado para declarar variáveis complexas, criar estruturas de repetição (loops), condicionais de negócio (If/Else), formatar datas ou manipular dados de APIs usando a linguagem proprietária do Studio.",
        "description_didactic": "Imagine o fluxo do Studio como uma rodovia com placas visuais. O Snippet é como se você abrisse o capô do carro no meio do caminho: ali dentro, você pode mexer diretamente no 'motor' (nas variáveis e na lógica), fazendo manutenções que apenas as placas visuais não conseguiriam fazer sozinhas.",
        "image_example": "snippet_canvas.png",
        "observations": [
            "É o bloco mais poderoso do Studio para manipulação de dados complexos.",
            "Permite testar trechos de código de forma isolada usando a ferramenta Text Debugger integrada.",
            "O tamanho total de texto acumulado dentro de uma action Snippet não deve estourar os limites da partição de memória do script."
        ]
    },
    "begin": {
        "name": "BEGIN",
        "category": "Ações / Actions",
        "icon": "beginicon.png",
        "audio": "transcricao_begin.mp3",
        "shortDesc": "Ponto de início obrigatório de execução de qualquer script no Studio.",
        "description_tech": "É o ponto de partida obrigatório de qualquer script no CXone Studio. Ele indica ao sistema exatamente onde o fluxo de execução deve começar quando uma interação (como uma chamada) é recebida e processada.",
        "description_didactic": "Pense nele como a porta de entrada de um prédio corporativo. Não importa o tamanho ou a complexidade do caminho lá dentro, todos os contatos precisam entrar por essa mesma porta principal para começar a jornada de atendimento.",
        "image_example": "begin_canvas.png",
        "observations": [
            "Indispensável em 100% dos fluxos estruturados.",
            "Não recebe parâmetros de entrada diretos no código do Snippet, servindo como gatilho de partida.",
            "A partir do BEGIN, o Studio segue as conexões sequenciais das pernas de saída das próximas Actions."
        ]
    },
    "runscript": {
        "name": "RUNSCRIPT",
        "category": "Ações / Actions",
        "icon": "runscripticon.png",
        "audio": "transcricao_runscript.mp3",
        "shortDesc": "Transfere a execução atual para um novo script, encerrando permanentemente o script de origem.",
        "description_tech": "Ação de desvio de fluxo que transfere o controle de execução e o estado da memória (variáveis ativas) para um script secundário do mesmo tipo de mídia. Ao invocar o RUNSCRIPT, o motor do CXone Studio finaliza o script pai, impossibilitando o retorno à rotina de origem. É o equivalente a um comando 'GOTO' entre arquivos.",
        "description_didactic": "Pense numa corrida de revezamento! O robô que estava correndo com o bastão (o script principal) passa a missão para o próximo corredor (o novo script) e sai da pista para ir embora descansar. O novo corredor assume a tarefa dali em diante com todas as informações que o primeiro passou.",
        "image_example": "runscript_canvas.png",
        "observations": [
            "O script original é encerrado definitivamente assim que o RUNSCRIPT é acionado (não há retorno).",
            "O script secundário deve estar obrigatoriamente na mesma pasta (ou subpasta) e possuir o mesmo tipo de mídia (ex: os dois devem ser de Voz ou os dois de Chat).",
            "Todas as variáveis já declaradas no primeiro script são transferidas intactas para o segundo script."
        ]
    },
    "runsub": {
        "name": "RUNSUB",
        "category": "Ações / Actions",
        "icon": "runsubicon.png",
        "audio": "transcricao_runsub.mp3",
        "shortDesc": "Executa um sub-script como uma sub-rotina, aguardando seu término para continuar o fluxo pai.",
        "description_tech": "Invoca um script secundário de forma síncrona (comportamento de 'function' ou 'subroutine'). O script principal é pausado na memória até que o sub-script em execução alcance a ação terminal RETURN. Permite injetar parâmetros (p1 a p9) na chamada e mapear um único valor de retorno na propriedade 'ReturnVariable'.",
        "description_didactic": "É como pedir para um assistente ir até o arquivo buscar uma informação específica enquanto você espera na sua mesa. Você dá as instruções do que ele precisa procurar (parâmetros), ele vai lá fazer a busca (executa o sub-script), e volta para te entregar apenas o resultado final (retorno) para que você possa continuar o seu próprio trabalho de onde parou.",
        "image_example": "runsub_canvas.png",
        "observations": [
            "Obrigatório: O sub-script deve conter a ação RETURN no final do fluxo para conseguir devolver o controle ao script principal.",
            "Permite passar múltiplos parâmetros para o sub-script, mas consegue capturar apenas um único valor de retorno por vez.",
            "Variáveis criadas internamente no sub-script são descartadas ao final da execução. Para preservá-las, devem ser declaradas usando o prefixo 'global:' dentro de um SNIPPET.",
            "Assim como o Runscript, ambos os scripts devem ser do mesmo tipo de mídia e estar na mesma hierarquia de pastas."
        ]
    },
    "return": {
        "name": "RETURN",
        "category": "Ações / Actions",
        "icon": "returnicon.png",
        "audio": "transcricao_return.mp3",
        "shortDesc": "Finaliza um sub-script e devolve o controle e um valor para o script principal.",
        "description_tech": "Atua como o terminador lógico obrigatório de um sub-script invocado pela ação RUNSUB. Ele devolve o fluxo de processamento de volta ao script pai (caller script) e permite exportar um único valor através da propriedade 'ReturnValue', que é capturado no script principal. Objetos complexos ou arrays devem ser serializados (como JSON via .asjson()) antes de serem retornados.",
        "description_didactic": "Lembra do assistente que você mandou buscar uma informação usando o RUNSUB? O RETURN é o momento exato em que ele volta, coloca o papel com a resposta final na sua mesa e diz: 'Missão cumprida, chefe! Pode continuar o seu trabalho de onde parou'.",
        "image_example": "return_canvas.png",
        "observations": [
            "Obrigatório no final de qualquer fluxo que atue como sub-script (invocado via RUNSUB).",
            "Retorna estritamente um único valor ou variável por vez.",
            "Dica de Ouro: Para retornar múltiplos dados, construa um objeto DYNAMIC, converta-o para string JSON e retorne essa string. O script principal só precisa converter de volta para objeto.",
            "Boas práticas exigem que um sub-script nunca seja abortado internamente com END ou HANGUP; ele deve sempre usar o RETURN para liberar o controle de volta ao pai de forma limpa."
        ]
    },
    "reqagent": {
        "name": "REQAGENT",
        "category": "Ações / Actions",
        "icon": "reqagenticon.png",
        "audio": "transcricao_reqagent.mp3",
        "shortDesc": "Solicita um agente com uma habilidade (Skill) específica para atender o contato atual.",
        "description_tech": "Altera o estado do contato de 'Prequeue' para 'Queued' no ACD (Automatic Call Distributor). A ação REQAGENT roteia a interação para o próximo agente disponível baseado na Skill selecionada e nas regras de Proficiência e Aceleração de Prioridade (Priority Management). Caso não haja agentes livres no momento da execução, o fluxo avança pelas ações subsequentes (formando um 'holding pattern') até que o contato seja efetivamente atendido (disparando o evento OnAnswer nos bastidores).",
        "description_didactic": "É como a recepcionista de uma clínica médica. Ela pega a sua ficha, vê qual especialidade você precisa (a 'Skill' do agente) e te coloca na fila do médico certo. Se o médico estiver ocupado, ela pede para você aguardar na sala de espera (o fluxo que vem logo após essa ação, onde você coloca uma musiquinha de espera) até que o médico fique livre para te chamar.",
        "image_example": "reqagent_canvas.png",
        "observations": [
            "Padrão de Espera (Holding Pattern): Logo após o REQAGENT, você deve criar um loop com ações como PLAY, WAIT ou MENU para tocar música de espera, informar a posição na fila ou oferecer transbordo para caixa postal.",
            "Bullseye Routing: Pode ser combinado com a ação UPDATECONTACT mais à frente no fluxo para expandir a busca por agentes (diminuindo a exigência de proficiência ou alterando a Skill) se o cliente esperar muito tempo na fila.",
            "Permite configurar 'Screen Pops' (abrir URLs ou sistemas automaticamente na tela do operador no MAX) e 'Zip Tones' (bipes de aviso sonoro indicando que uma nova chamada caiu no fone do agente).",
            "Cuidado ao usar a gestão de prioridade customizada (Custom PriorityManagement): se muitos contatos atingirem a 'MaxPriority' ao mesmo tempo, o roteamento perderá a eficiência."
        ]
    },
    "onanswer": {
        "name": "ONANSWER",
        "category": "Ações / Actions",
        "icon": "onanswericon.png",

        "audio": "transcricao_onanswer.mp3",
        "shortDesc": "Processa lógicas em background no momento exato em que um agente ou cliente atende a chamada.",
        "description_tech": "Tratador assíncrono de eventos (Event Handler) acionado no instante em que a perna de comunicação é estabelecida com um agente humano (ou quando o cliente atende, em campanhas de discador automático). Ao ser disparado, qualquer execução que estava ocorrendo na fila de espera (holding pattern do REQAGENT) é imediatamente abortada, e a execução paralela salta para esta ação. Ele preenche automaticamente variáveis de contexto do agente, como FIRST (nome), LAST (sobrenome) e AGENTID.",
        "description_didactic": "Sabe aquela musiquinha de espera que fica rodando em loop enquanto você aguarda na fila? O OnAnswer é o interruptor automático que desliga essa música! Assim que o atendente diz 'Alô', esse bloco acorda imediatamente nos bastidores para parar a rotina de espera, anotar qual foi o operador que atendeu a chamada (salvando o nome e o ID dele) e registrar que a conversa oficial começou.",
        "image_example": "onanswer_canvas.png",
        "observations": [
            "É um tratador de eventos solto no Canvas (Event Action). Ele não recebe conexões de entrada de outras ações, pois ele reage automaticamente ao evento de atendimento.",
            "Não é compatível com canais digitais (para interações de texto/chat, utiliza-se a ação ONASSIGNMENT).",
            "Não é disparado em chamadas ativas (Outbound) feitas manualmente pelo agente. Nesses casos manuais, a própria ação BEGIN assume esse papel.",
            "Excelente ponto estratégico do script para acionar gravações de tela/voz ou disparar alertas no sistema CRM (Screen Pops)."
        ]
    },
    "onhold": {
                "name": "ONHOLD",
                "category": "Ações / Actions",
                "icon": "onholdicon.png",
                "audio": "transcricao_onhold.mp3",
                "shortDesc": "Executa tarefas específicas, como tocar música de espera, quando o agente coloca a chamada em retenção.",
                "description_tech": "Ação de evento (Event Action) disparada assincronamente quando o agente coloca a interação ativa em retenção (hold) por meio da interface de atendimento (como o MAX). Sem esta Ação no script, o canal de áudio do cliente ficará completamente mudo durante o período de retenção. Comumente, o fluxo derivado do ONHOLD utiliza a Tool PLAY para executar mídia de áudio até que a chamada seja recuperada pelo agente.",
                "description_didactic": "O termo 'On Hold' significa literalmente 'Em Espera' em inglês. Sabe aquele momento em que o atendente diz 'Aguarde um momento na linha, por favor' e você começa a ouvir uma musiquinha? É exatamente essa Ação que entra em cena! Se o programador esquecer de colocar essa Tool no script, o cliente vai ficar no mais absoluto silêncio, vai achar que a ligação caiu e provavelmente vai desligar o telefone.",
                "image_example": "onhold_canvas.png",
                "observations": [
                    "Trata-se de uma Ação de evento autônoma, ou seja, fica solta no Canvas e não recebe conexões de entrada de outras Ações.",
                    "Geralmente é conectada a uma Ação PLAY ou MENU para manter o cliente engajado com músicas ou anúncios durante a pausa.",
                    "Assim que o agente retira a chamada da retenção (retoma o atendimento), o áudio disparado por esta Ação é imediatamente interrompido."
                ]
    },
    "blindxfer": {
        "name": "BLINDXFER",
        "category": "Ações / Actions",
        "icon": "blindxfericon.png",
        "audio": "transcricao_blindxfer.mp3",
        "shortDesc": "Transfere a chamada para um número externo e libera imediatamente os recursos do sistema.",
        "description_tech": "Ação terminal de roteamento que executa uma transferência cega (Blind Transfer) para um número externo (PSTN). Diferente da Ação TRANSFER, o BLINDXFER libera instantaneamente a porta de telefonia (Voice Port) do CXone, repassando todo o controle da chamada para a operadora de destino. Por liberar a porta, essa Tool cessa imediatamente a gravação, o monitoramento e a bilhetagem (reporting) da interação na plataforma, acionando em seguida o evento ONRELEASE.",
        "description_didactic": "O termo 'Blind Xfer' (abreviação de Blind Transfer) significa literalmente 'Transferência Cega'. Imagine que você é um porteiro. Alguém chega procurando uma loja vizinha. Você apenas aponta a direção, diz 'É no prédio ao lado' e volta ao seu posto. Você não acompanha a pessoa até lá para saber se a loja está aberta ou fechada. É exatamente isso que esta Ação faz: ela despacha a ligação para um número de fora e 'lava as mãos'. O lado bom é que o seu sistema fica livre para atender outra pessoa rapidamente; o lado ruim é que, se der caixa postal lá do outro lado, você não tem como 'puxar' o cliente de volta.",
        "image_example": "blindxfer_canvas.png",
        "observations": [
            "Economia de recursos: Como a plataforma não fica segurando a ligação, as portas do CXone são liberadas e a cobrança de uso da porta é encerrada.",
            "Caminho sem volta: Se a transferência falhar (por problemas na rede de destino), a chamada será derrubada e não há como a plataforma recuperar o cliente.",
            "O número que vai aparecer no identificador de chamadas (Bina/ANI) de quem receber a ligação será o do cliente original, e não o número da sua central.",
            "Compatível apenas com scripts de mídia de Voz (Phone)."
        ]
    },
    "ontransfer": {
            "name": "ONTRANSFER",
            "category": "Ações / Actions",
            "icon": "ontransfericon.png",
            "audio": "transcricao_ontransfer.mp3",
            "shortDesc": "Disparado automaticamente quando um contato é transferido pelo agente na interface de atendimento.",
            "description_tech": "Ação de evento (Event Action) disparada de forma assíncrona pelo ACD assim que o status da interação muda para 'Transferred'. Isso ocorre, por exemplo, quando o agente clica no botão 'Transfer' dentro do MAX para redirecionar o cliente a outra Skill, ramal ou número externo. Permite injetar lógicas de background e processamento de dados transacionais antes do contato assumir seu novo destino.",
            "description_didactic": "O termo 'On Transfer' significa literalmente 'Ao Transferir' ou 'Na Transferência'. Pense nesta Tool como um carimbador em uma esteira de bagagens: toda vez que o atendente decide enviar o cliente para outro setor (como do Suporte para o Financeiro), esse bloco percebe o movimento e 'carimba' o sistema avisando que ocorreu uma transferência. Isso permite que você rode tarefas rápidas nos bastidores nesse exato momento de passagem.",
            "image_example": "ontransfer_canvas.png",
            "observations": [
                "Trata-se de uma Ação de evento (Event Action), ficando solta no Canvas. É permitido usar apenas um bloco ONTRANSFER por script.",
                "Atenção à exceção: A transferência cega feita pela Ação BLINDXFER NÃO aciona esta Tool! O BlindXfer dispara diretamente a Ação ONRELEASE.",
                "Para interações puramente digitais (como Chat ou SMS), a Ação correta para interceptar transferências entre agentes é o ONASSIGNMENT."
            ]
        },
}
