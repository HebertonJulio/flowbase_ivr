# Padrão visual para mini-scripts no Desktop Studio

Este documento registra o padrão interno usado pelo FlowBase para posicionar
actions geradas por COPYCOLA. Ele complementa as regras funcionais da NICE, mas
não substitui a documentação oficial.

## Menu com tratativa, CASE e limite de tentativas

A referência visual atual foi validada manualmente no Desktop Studio com cinco
rotas. A composição aprovada segue estas regras:

1. O caminho principal fica em uma linha horizontal compacta:
   `BEGIN → setVars → VOICEPARAMS → MENU → Trata Menu → CASE`.
2. As coordenadas X dessa linha são, respectivamente:
   `48`, `144`, `256`, `368`, `480` e `608`.
3. O eixo Y preferencial da linha principal é `368`.
4. Os destinos ficam à direita do CASE, em `X = 800` quando não existe Script
   Point. As rotas usam espaçamento vertical de `112` pixels e ficam
   centralizadas em relação ao CASE.
5. Quando houver Script Point, ele ocupa `X = 800` e o destino final avança para
   `X = 960`, preservando o mesmo Y da rota.
6. A árvore de rejeição fica acima da linha principal. O CASE aponta para
   `maxREJ`; o caminho falso toca `Mensagem REJ` e volta ao MENU; o verdadeiro
   segue para `Finalização REJ` e `HANGUP`.
7. A árvore de silêncio fica abaixo da linha principal. O CASE aponta para
   `maxSIL`; o caminho falso toca `Mensagem SIL` e volta ao MENU; o verdadeiro
   segue para `Finalização SIL` e `HANGUP`.

Para cinco áreas, o resultado de referência é:

| Action | X | Y |
| --- | ---: | ---: |
| BEGIN | 48 | 368 |
| setVars | 144 | 368 |
| VOICEPARAMS | 256 | 368 |
| MENU | 368 | 368 |
| Trata Menu | 480 | 368 |
| CASE | 608 | 368 |
| maxREJ | 480 | 240 |
| Mensagem REJ | 368 | 240 |
| Finalização REJ | 480 | 128 |
| HANGUP REJ | 480 | 48 |
| maxSIL | 480 | 480 |
| Mensagem SIL | 368 | 480 |
| Finalização SIL | 480 | 576 |
| HANGUP SIL | 480 | 672 |
| Destinos 1 a 5 | 800 | 144, 256, 368, 480, 592 |

## Menu sem CASE: corredores separados

No modo que usa as saídas nativas do `MENU`, não se deve reutilizar o corredor
horizontal do layout com CASE. As linhas das opções numéricas saem diretamente
do MENU e precisam alcançar os destinos sem atravessar as actions de rejeição
ou silêncio.

A referência validada manualmente no Desktop Studio com cinco rotas segue estas
regras:

1. O caminho principal usa `Y = 384` e termina no `MENU` em `X = 848`.
2. Os destinos ficam exclusivamente à direita do MENU. O Script Point ocupa
   `X = 1280` e o destino final ocupa `X = 1440`. Sem Script Point, o destino
   ocupa `X = 1280`.
3. O tratamento de exceções ocupa a área à esquerda e a coluna do MENU:
   contador em `X = 592`, IF em `X = 720` e mensagem de nova tentativa em
   `X = 848`.
4. Rejeição fica acima do MENU. Silêncio fica abaixo. Esses caminhos não podem
   ser colocados entre `X = 848` e `X = 1280`, pois essa faixa é reservada às
   conexões `1...9`.
5. `Default` aponta para o contador de rejeição e `Timeout` aponta para o
   contador de silêncio. Depois do contador, o fluxo segue para IF ou RUNSUB.
6. A mensagem de nova tentativa retorna ao MENU pela mesma coluna `X = 848`,
   evitando uma diagonal através da árvore de destinos.

Para cinco áreas com Script Point, o resultado de referência é:

| Action | X | Y |
| --- | ---: | ---: |
| BEGIN | 528 | 384 |
| setVars | 624 | 384 |
| VOICEPARAMS | 736 | 384 |
| MENU | 848 | 384 |
| Contador REJ | 592 | 256 |
| maxREJ / RUNSUB REJ | 720 | 256 |
| Mensagem REJ | 848 | 256 |
| Finalização REJ | 720 | 144 |
| HANGUP REJ | 720 | 64 |
| Contador SIL | 592 | 528 |
| maxSIL / RUNSUB SIL | 720 | 528 |
| Mensagem SIL | 848 | 528 |
| Finalização SIL | 720 | 624 |
| HANGUP SIL | 720 | 720 |
| Script Points 1 a 5 | 1280 | 160, 272, 384, 496, 608 |
| Destinos 1 a 5 | 1440 | 160, 272, 384, 496, 608 |

Esses valores formam uma referência, não coordenadas universais. Quando a
quantidade de opções mudar, o gerador pode deslocar o eixo Y para manter
coordenadas positivas. A separação de corredores é obrigatória: exceções à
esquerda, MENU no centro e opções/destinos à direita.

## Regra obrigatória de tentativas

- `Trata Menu` incrementa `global:tentativas_rej` no `DEFAULT` e
  `global:tentativas_sil` no caminho de entrada vazia.
- As rotas `rej` e `sil` do CASE nunca voltam diretamente ao MENU.
- No modo local, cada rota passa por um IF com a expressão
  `global:tentativas_* > limite`.
- No IF, `True` usa `Index: 0` e `KeyName: "0"`; `False` usa `Index: 1` e
  `KeyName: "1"`.
- O limite é configurável no gerador. Com limite `2`, a terceira falha encerra a
  interação.
- O caminho falso sempre toca a mensagem de orientação antes de retornar ao
  MENU. O verdadeiro sempre passa por uma mensagem final e depois por HANGUP.

## Tratamento por subscripts

Quando o usuário escolher tratamento via RUNSUB, o gerador deve produzir três
COPYCOLAs independentes:

1. Script principal: o CASE envia `rej` para `Runsub REJ` e `sil` para
   `Runsub SIL`. Após o RETURN do subscript, ambos voltam ao MENU.
2. Subscript REJ: `BEGIN → IF`. Se o limite foi excedido, toca
   `finaliza_invalido.wav` e executa HANGUP. Caso contrário, toca `invalido.wav`
   e executa RETURN.
3. Subscript SIL: `BEGIN → IF`. Se o limite foi excedido, toca
   `finaliza_silencio.wav` e executa HANGUP. Caso contrário, toca `silencio.wav`
   e executa RETURN.

Os caminhos dos RUNSUBs no principal são configuráveis e aceitam interpolação,
por exemplo `{global:caminho}Script_REJ` e `{global:caminho}Script_SIL`. Os
áudios dos subscripts são carregados a partir de `global:audiosPath`.

## Adaptação entre uma e nove áreas

O gerador usa um micro-grid de `112` pixels. No modo com CASE, as rotas são
centralizadas em `Y = 368`; no modo sem CASE, em `Y = 384`. Quando a quantidade
de áreas exigiria coordenadas menores que `Y = 48`, o primeiro destino é fixado
em `Y = 48` e toda a linha principal desce para continuar centralizada na
árvore.

Essa adaptação evita coordenadas negativas e mantém:

- a linha principal alinhada;
- as árvores de rejeição acima e silêncio abaixo da linha principal;
- cada rota do CASE em uma linha própria;
- Script Point e destino final alinhados horizontalmente;
- corredores livres entre o ponto de decisão e os destinos;
- nenhuma linha de conexão atravessando uma action intermediária.

## Evento de envio dos Script Points

Quando o envio da trilha por email estiver habilitado, o par
`ONRELEASE → EMAIL` deve formar uma ilha de evento abaixo do restante do
script:

- nenhuma action do fluxo principal aponta para `ONRELEASE`;
- `ONRELEASE` aponta somente para `EMAIL`;
- as duas actions permanecem no mesmo eixo Y, em `X = 80` e `X = 208`;
- o eixo Y é calculado 128 pixels abaixo do ponto mais baixo ocupado pelo fluxo;
- `EMAIL` não possui próxima action.

Com cinco opções no MENU sem CASE, o ponto mais baixo é o `HANGUP SIL` em
`Y = 720`, portanto a referência do par é `Y = 848`. Em fluxos com outra
quantidade de opções, o valor muda para preservar a distância e impedir que a
conexão atravesse outras actions.

Alterações futuras no gerador devem preservar esse padrão, salvo quando um fluxo
possuir uma topologia diferente que exija articulação explícita em `Segments`.
