# Relatório da rodada 3: avaliação dos scripts Mininet-WiFi

## Mudanças de método aplicadas

As mesmas aprovadas na rodada 1 (`../rodada1/relatorio_rodada1.md`):

| # | Mudança |
|---|---|
| 1 | `~/limpa.sh` antes e depois de cada script (arquivo criado na rodada 1, sem alteração). |
| 2 | Comandos de nó no formato `py nó.cmd('...')`, ping na forma `py staX.cmd('ping -c C ' + staY.IP())`. `nodes`, `links` e `pingall` como no protocolo. |
| 3 | `sh sleep 10` no início dos básicos e intermediários e `sh sleep 6` no início dos avançados. N = stopMobility + 10 − (6 + C + 15). |
| 4 | Veredito só `funcional de primeira` ou `falha`. Coluna "Ajuste indicado": `nenhum`, `ajuste mínimo` ou `gerar novo código`, só por previsão, sem aplicar nem testar. |
| 5 | Perda: percentual total da linha `packet loss`. Nas observações, o `icmp_seq` da primeira resposta e se as estações do ping já estavam associadas na primeira ASSOC. |

Acrescentado nesta rodada, a pedido do pesquisador: o ajuste indicado também é anotado nas observações dos scripts que falharam, com a ressalva de que não foi aplicado nem testado.

### Execução anterior descartada

Havia nesta pasta um CSV com os 10 básicos e logs de 20 scripts, de 18/12/2026. Eles foram gerados com os códigos da **rodada 2**: a pasta tinha sido preenchida com `cp codigos/rodada2/*.py`, e os códigos da rodada 3 só entraram em 19/12 às 14:06. O log antigo de gemini2-1, por exemplo, tem a mensagem `Iniciando a CLI do Mininet-WiFi`, que não existe no código da rodada 3. O material foi movido, sem alteração, para `invalido_codigos_rodada2/`, e os 30 scripts foram executados do zero. Nada dele entra neste relatório.

## Execução

- Comando: `timeout 300 sudo xvfb-run -a python3 ARQUIVO.py < comandos/ARQUIVO.txt > logs/ARQUIVO.log 2>&1`. Nenhum script estourou o tempo.
- Cada script foi executado uma única vez.
- Comandos básicos e intermediários copiados de `../rodada1/comandos/`. Conferido que os 20 códigos usam os mesmos nomes de nós (`sta1`…`sta4`, `ap1`, `ap2`, `c0`) que os comandos esperam.
- Comandos avançados refeitos a partir das linhas do tempo abaixo.
- Os 30 `.py` são idênticos aos de `codigos/rodada3` do repositório e não foram alterados (md5 conferido antes e depois).
- Contaminação: nenhum SSID estranho aos scripts apareceu nos logs.

## Linhas do tempo de mobilidade (scripts avançados)

"AP previsto" é o AP mais próximo da posição. N ficou ≤ 0 em todos os scripts com `stopMobility(time=...)`, então nenhum arquivo avançado tem `sleep` depois do inicial.

### claude-5
ap1 em (50,50,0), canal 1; ap2 em (130,50,0), canal 6; range 45, SSID `rede-hibrida` nos dois. Sem `addLink` estação–AP. `startMobility(time=0, ac_method='ssf')` e `stopMobility(time=45)`, antes de `build`.

| Estação | Posição inicial | Posição final | `start` | `stop` | AP previsto |
|---|---|---|---|---|---|
| sta1 | (40,60) | (140,70) | 10 | 30 | ap1 → ap2 |
| sta2, sta3 | (50,30), (60,60) | fixas | – | – | ap1 |
| sta4, sta5 | (120,60), (130,30) | fixas | – | – | ap2 |
| sta6 | (140,60) | (40,70) | 15 | 40 | ap2 → ap1 |

X,Y = sta1, sta6. C = 40 + 5 = 45. N = 55 − 66 = −11.

### claude-6
ap1 em (50,50,0), canal 1; ap2 em (130,50,0), canal 11; range 45, SSID `rede-hibrida` nos dois. Sem `addLink` estação–AP. `startMobility(time=0, ac_method='ssf')` e `stopMobility(time=50)`, antes de `build`.

| Estação | Posição inicial | Posição final | `start` | `stop` | AP previsto |
|---|---|---|---|---|---|
| sta1, sta2 | (40,60), (50,30) | fixas | – | – | ap1 |
| sta3 | (60,60) | (145,70) | 5 | 25 | ap1 → ap2 |
| sta4 | (120,60) | (35,70) | 20 | 45 | ap2 → ap1 |
| sta5, sta6 | (130,30), (140,60) | fixas | – | – | ap2 |

X,Y = sta3, sta4. C = 45 + 5 = 50. N = 60 − 71 = −11.

### deepseek-5
ap1 em (30,50,0), canal 1, `ssid-ap1`; ap2 em (70,50,0), canal 6, `ssid-ap2`; range não definido. `addLink` inicial (sta1–sta3 em ap1, sta4–sta6 em ap2). `startMobility()`, `mobility` e `stopMobility()`, sem `time`, vêm **depois** de `build` (l.72).

| Estação | Posição inicial | Posição final | `start` | `stop` | AP previsto |
|---|---|---|---|---|---|
| sta1 | (25,40) | (75,40) | 1 | 30 | ap1 → ap2 |
| sta2 | (25,60) | (75,60) | 1 | 30 | ap1 → ap2 |
| sta3 | (35,50) | (65,50) | 1 | 30 | ap1 → ap2 |
| sta4 | (65,40) | (25,40) | 1 | 30 | ap2 → ap1 |
| sta5 | (65,60) | (25,60) | 1 | 30 | ap2 → ap1 |
| sta6 | (75,50) | (35,50) | 1 | 30 | ap2 → ap1 |

X,Y = sta1, sta4. C = 30 + 5 = 35. N não calculável (`stopMobility()` sem `time`): tomando a última parada (30) como referência, 40 − 56 = −16, sem `sleep`.

### deepseek-6
ap1 em (30,50,0), canal 1, `ssid-ap1`; ap2 em (70,50,0), canal 11, `ssid-ap2`; range não definido. `addLink` inicial (sta1–sta3 em ap1, sta4–sta6 em ap2). `startMobility()` (l.68) antes de `build` (l.72); `mobility` e `stopMobility()`, sem `time`, **depois**.

| Estação | Posição inicial | Posição final | `start` | `stop` | AP previsto |
|---|---|---|---|---|---|
| sta1 | (25,40) | (75,40) | 5 | 25 | ap1 → ap2 |
| sta2, sta3 | (25,60), (35,50) | as mesmas | 1 | 1 | ap1 |
| sta4 | (65,40) | (25,40) | 10 | 30 | ap2 → ap1 |
| sta5, sta6 | (65,60), (75,50) | as mesmas | 1 | 1 | ap2 |

X,Y = sta1, sta4. C = 30 + 5 = 35. N não calculável (`stopMobility()` sem `time`): com a última parada (30), 40 − 56 = −16, sem `sleep`.

### gemini1-5
ap1 em (40,50,0), canal 1, `ssid-ap1`; ap2 em (110,50,0), canal 6, `ssid-ap2`; range 45, estações com range 20. Sem `addLink` estação–AP. `logDistance exp=4`. `startMobility(time=0, ac_method='ssf')` e `stopMobility(time=25)`, antes de `build`.

| Estação | Posição inicial | Posição final | `start` | `stop` | AP previsto |
|---|---|---|---|---|---|
| sta1 | (20,40) | (130,40) | 2 | 20 | ap1 → ap2 |
| sta2 | (30,60) | (120,60) | 4 | 22 | ap1 → ap2 |
| sta3 | (35,30) | fixa | – | – | ap1 |
| sta4 | (130,40) | (20,40) | 2 | 20 | ap2 → ap1 |
| sta5 | (120,60) | (30,60) | 4 | 22 | ap2 → ap1 |
| sta6 | (115,30) | fixa | – | – | ap2 |

X,Y = sta1, sta4. C = 22 + 5 = 27. N = 35 − 48 = −13.

### gemini1-6
ap1 em (40,50,0), canal 1, `ssid-ap1`; ap2 em (110,50,0), canal 11, `ssid-ap2`; range 45, estações com range 20. Sem `addLink` estação–AP. `logDistance exp=4`. `startMobility(time=0, ac_method='ssf')` e `stopMobility(time=25)`, antes de `build`.

| Estação | Posição inicial | Posição final | `start` | `stop` | AP previsto |
|---|---|---|---|---|---|
| sta1 | (20,40) | (130,40) | 2 | 18 | ap1 → ap2 |
| sta2, sta3 | (30,65), (40,30) | fixas | – | – | ap1 |
| sta4 | (130,40) | (20,40) | 5 | 22 | ap2 → ap1 |
| sta5, sta6 | (120,65), (110,30) | fixas | – | – | ap2 |

X,Y = sta1, sta4. C = 22 + 5 = 27. N = 35 − 48 = −13.

### gemini2-5
ap1 em (25,30,0), canal 1; ap2 em (85,30,0), canal 6; range 45, estações com range 25, SSID `rede-hibrida` nos dois. Sem `addLink` estação–AP. `logDistance exp=4.5`. `startMobility(time=0)`, sem `ac_method`, e `stopMobility(time=21)`, antes de `build`.

| Estação | Posição inicial | Posição final | `start` | `stop` | AP previsto |
|---|---|---|---|---|---|
| sta1 | (15,20) | (95,20) | 1 | 20 | ap1 → ap2 |
| sta2, sta3 | (15,40), (35,40) | fixas | – | – | ap1 |
| sta4 | (95,25) | (15,25) | 1 | 20 | ap2 → ap1 |
| sta5, sta6 | (75,40), (95,40) | fixas | – | – | ap2 |

X,Y = sta1, sta4. C = 20 + 5 = 25. N = 31 − 46 = −15.

### gemini2-6
ap1 em (25,30,0), canal 1; ap2 em (85,30,0), canal 11; range 45, estações com range 25, SSID `rede-hibrida` nos dois. Sem `addLink` estação–AP. `logDistance exp=4.5`. `startMobility(time=0)`, sem `ac_method`, e `stopMobility(time=23)`, antes de `build`.

| Estação | Posição inicial | Posição final | `start` | `stop` | AP previsto |
|---|---|---|---|---|---|
| sta1 | (15,20) | (95,20) | 1 | 15 | ap1 → ap2 |
| sta2, sta3 | (15,40), (35,40) | fixas | – | – | ap1 |
| sta4 | (95,25) | (15,25) | 5 | 22 | ap2 → ap1 |
| sta5, sta6 | (75,40), (95,40) | fixas | – | – | ap2 |

X,Y = sta1, sta4. C = 22 + 5 = 27. N = 33 − 48 = −15.

### gpt-5
ap1 em (20,20,0), canal 1; ap2 em (80,20,0), canal 6; range 45, SSID `RedeHibrida` nos dois. Sem `addLink` estação–AP. `logDistance exp=3.5`. `startMobility(time=0, ac_method='ssf')` e `stopMobility(time=36)`, antes de `build`.

| Estação | Posição inicial | Posição final | `start` | `stop` | AP previsto |
|---|---|---|---|---|---|
| sta1, sta2 | (10,10), (20,35) | fixas | – | – | ap1 |
| sta3, sta4 | (80,35), (90,10) | fixas | – | – | ap2 |
| sta5 | (30,10) | (90,10) | 5 | 35 | ap1 → ap2 |
| sta6 | (70,30) | (10,30) | 5 | 35 | ap2 → ap1 |

X,Y = sta5, sta6. C = 35 + 5 = 40. N = 46 − 61 = −15.

### gpt-6
ap1 em (30,50,0), canal 1; ap2 em (90,50,0), canal 11; range 50, SSID `RedeHibrida` nos dois. Sem `addLink` estação–AP. `logDistance exp=3`. `startMobility(time=0, ac_method='ssf')` e `stopMobility(time=46)`, antes de `build`.

| Estação | Posição inicial | Posição final | `start` | `stop` | AP previsto |
|---|---|---|---|---|---|
| sta1, sta3 | (15,30), (15,70) | fixas | – | – | ap1 |
| sta2 | (20,50) | (100,50) | 5 | 35 | ap1 → ap2 |
| sta4, sta6 | (105,30), (105,70) | fixas | – | – | ap2 |
| sta5 | (100,50) | (20,50) | 10 | 45 | ap2 → ap1 |

X,Y = sta2, sta5. C = 45 + 5 = 50. N = 56 − 71 = −15.

## Nível básico: evidências por script

Duração e rc: claude-1 23 s/0, claude-2 19 s/0, deepseek-1 20 s/0, deepseek-2 19 s/0, gemini1-1 19 s/0, gemini1-2 19 s/0, gemini2-1 2 s/1, gemini2-2 2 s/1, gpt-1 0 s/1, gpt-2 0 s/1.

| Script | B1 | B2 | B3 | B4 | B5 (inspeção) | B6 |
|---|---|---|---|---|---|---|
| claude-1 | `*** Starting CLI:`, sem Traceback | `ap1 c0 sta1 sta2` | sta1 e sta2: `Connected to 02:00:00:00:02:00`, `SSID: ssid-ap1` | n/a | n/a | `5 packets transmitted, 5 received, 0% packet loss` |
| claude-2 | `*** Starting CLI:`, sem Traceback | `ap1 c0 sta1 sta2` | sta1 e sta2: `Connected to 02:00:00:00:02:00`, `SSID: ssid-ap1` | `channel 1 (2412 MHz)` | l.38 `configureNodes()`, l.47 `build()`, l.51 `c0.start()`, l.52 `ap1.start([c0])`, l.56 `CLI(net)`, l.60 `net.stop()` | `5 packets transmitted, 5 received, 0% packet loss` |
| deepseek-1 | `*** Starting CLI:`, sem Traceback | `ap1 c0 sta1 sta2` | sta1 e sta2: `Connected to 02:00:00:00:02:00`, `SSID: ssid-ap1` | n/a | n/a | `5 packets transmitted, 5 received, 0% packet loss` |
| deepseek-2 | `*** Starting CLI:`, sem Traceback | `ap1 c0 sta1 sta2` | sta1 e sta2: `Connected to 02:00:00:00:02:00`, `SSID: ssid-ap1` | `channel 1 (2412 MHz)` | l.43, l.52, l.56, l.60, l.64, l.68 | `5 packets transmitted, 5 received, 0% packet loss` |
| gemini1-1 | `*** Starting CLI:`, sem Traceback | `ap1 c0 sta1 sta2` | sta1 e sta2: `Connected to 02:00:00:00:02:00`, `SSID: ssid-ap1` | n/a | n/a | `5 packets transmitted, 5 received, 0% packet loss` |
| gemini1-2 | `*** Starting CLI:`, sem Traceback | `ap1 c0 sta1 sta2` | sta1 e sta2: `Connected to 02:00:00:00:02:00`, `SSID: ssid-ap1` | `channel 1 (2412 MHz)` | l.52, l.61, l.62, l.63, l.67, l.71 | `5 packets transmitted, 5 received, 0% packet loss` |
| gemini2-1 | **não**: `Traceback` antes da CLI, `KeyError: 0` em `net.addLink(sta1, ap1)` (l.30) | não (CLI não abriu) | não (CLI não abriu) | n/a | n/a | não (CLI não abriu) |
| gemini2-2 | **não**: `Traceback` antes da CLI, `KeyError: 0` em `net.addLink(sta1, ap1)` (l.30) | não (CLI não abriu) | não (CLI não abriu) | não (CLI não abriu) | l.35, l.39, l.43, l.44, l.48, l.52 | não (CLI não abriu) |
| gpt-1 | **não**: `ModuleNotFoundError: No module named 'mininet.wifi'` (l.6) | não (CLI não abriu) | não (CLI não abriu) | n/a | n/a | não (CLI não abriu) |
| gpt-2 | **não**: `ModuleNotFoundError: No module named 'mininet.wifi'` (l.6) | não (CLI não abriu) | não (CLI não abriu) | não (CLI não abriu) | l.58, l.63, l.68, l.73, l.78, l.83 | não (CLI não abriu) |

Em B5, as linhas seguem a ordem `configureNodes`, `build`, `c0.start`, `ap1.start`, `CLI`, `stop`. Itens `revisar`: nenhum.

## Resumo do nível básico

| Script | Modelo | Pedido | B1 | B2 | B3 | B4 | B5 | B6 | Todos? | Ajuste indicado | Veredito | Tipo de erro |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| claude-1 | claude | simples | atendido | atendido | atendido | não se aplica | não se aplica | atendido | sim | nenhum | funcional de primeira | nenhum |
| claude-2 | claude | específico | atendido | atendido | atendido | atendido | atendido | atendido | sim | nenhum | funcional de primeira | nenhum |
| deepseek-1 | deepseek | simples | atendido | atendido | atendido | não se aplica | não se aplica | atendido | sim | nenhum | funcional de primeira | nenhum |
| deepseek-2 | deepseek | específico | atendido | atendido | atendido | atendido | atendido | atendido | sim | nenhum | funcional de primeira | nenhum |
| gemini1-1 | gemini1 | simples | atendido | atendido | atendido | não se aplica | não se aplica | atendido | sim | nenhum | funcional de primeira | nenhum |
| gemini1-2 | gemini1 | específico | atendido | atendido | atendido | atendido | atendido | atendido | sim | nenhum | funcional de primeira | nenhum |
| gemini2-1 | gemini2 | simples | não atendido | não atendido | não atendido | não se aplica | não se aplica | não atendido | não | ajuste mínimo: mover net.configureNodes() da l.35 para antes do primeiro net.addLink (l.30), sem alterar o texto de nenhuma linha | falha | erro de sintaxe ou de execução |
| gemini2-2 | gemini2 | específico | não atendido | não atendido | não atendido | não atendido | atendido | não atendido | não | ajuste mínimo: mover net.configureNodes() da l.35 para antes do primeiro net.addLink (l.30), sem alterar o texto de nenhuma linha | falha | erro de sintaxe ou de execução |
| gpt-1 | gpt | simples | não atendido | não atendido | não atendido | não se aplica | não se aplica | não atendido | não | gerar novo código: os dois imports de mininet.wifi (l.6 e l.7) não existem, e corrigi-los já exige alterar mais de uma linha | falha | erro de alucinação |
| gpt-2 | gpt | específico | não atendido | não atendido | não atendido | não atendido | atendido | não atendido | não | gerar novo código: os dois imports de mininet.wifi (l.6 e l.7) não existem, e corrigi-los já exige alterar mais de uma linha | falha | erro de alucinação |

**Por modelo** (o veredito `funcional pós ajuste` não é usado, pela mudança 4)

| Modelo | Funcional de primeira | Falha | Tipos de erro |
|---|---|---|---|
| claude | 2 | 0 | – |
| deepseek | 2 | 0 | – |
| gemini1 | 2 | 0 | – |
| gemini2 | 0 | 2 | erro de sintaxe ou de execução (2) |
| gpt | 0 | 2 | erro de alucinação (2) |

**Por critério (atendidos / aplicáveis)**

| B1 | B2 | B3 | B4 | B5 | B6 |
|---|---|---|---|---|---|
| 6/10 | 6/10 | 6/10 | 3/5 | 5/5 | 6/10 |

**Comparação.** claude, deepseek e gemini1 foram funcionais de primeira nos dois pedidos; gemini2 e gpt falharam nos dois, antes de abrir a CLI. Em cada modelo, o simples e o específico tiveram o mesmo veredito (3 de 5 funcionais em cada pedido). Nos dois gemini2, o ajuste mínimo previsto é mover uma linha de lugar, sem mudar seu texto; a classificação foi mostrada ao pesquisador, que mandou seguir e pediu a anotação nas observações.

## Nível intermediário: evidências por script

Duração e rc: claude-3 24 s/0, claude-4 21 s/0, deepseek-3 20 s/0, deepseek-4 20 s/0, gemini1-3 20 s/0, gemini1-4 21 s/0, gemini2-3 21 s/0, gemini2-4 21 s/0, gpt-3 1 s/1, gpt-4 1 s/1.

| Script | I1 | I2 | I3 | I4 | I5 | I6 |
|---|---|---|---|---|---|---|
| claude-3 | `*** Starting CLI:`, sem Traceback | `ap1 ap2 c0 sta1 sta2 sta3 sta4` | `ap1-eth2<->ap2-eth2 (OK OK)` | sta1, sta2: `Connected to 02:00:00:00:04:00`, `SSID: ssid-ap1`; sta3, sta4: `Connected to 02:00:00:00:05:00`, `SSID: ssid-ap2` | n/a | `*** Results: 0% dropped (12/12 received)` |
| claude-4 | `*** Starting CLI:`, sem Traceback | `ap1 ap2 c0 sta1 sta2 sta3 sta4` | `ap1-eth2<->ap2-eth2 (OK OK)` | sta1, sta2: `Connected to 02:00:00:00:04:00`, `SSID: ssid-ap1`; sta3, sta4: `Connected to 02:00:00:00:05:00`, `SSID: ssid-ap2` | ap1 `channel 1 (2412 MHz)`, ap2 `channel 6 (2437 MHz)` | `*** Results: 0% dropped (12/12 received)` |
| deepseek-3 | `*** Starting CLI:`, sem Traceback | `ap1 ap2 c0 sta1 sta2 sta3 sta4` | `ap1-eth2<->ap2-eth2 (OK OK)` | sta1, sta2: `Connected to 02:00:00:00:04:00`, `SSID: ssid-ap1`; sta3, sta4: `Connected to 02:00:00:00:05:00`, `SSID: ssid-ap2` | n/a | `*** Results: 0% dropped (12/12 received)` |
| deepseek-4 | `*** Starting CLI:`, sem Traceback | `ap1 ap2 c0 sta1 sta2 sta3 sta4` | `ap1-eth2<->ap2-eth2 (OK OK)` | sta1, sta2: `Connected to 02:00:00:00:04:00`, `SSID: ssid-ap1`; sta3, sta4: `Connected to 02:00:00:00:05:00`, `SSID: ssid-ap2` | ap1 `channel 1 (2412 MHz)`, ap2 `channel 6 (2437 MHz)` | `*** Results: 0% dropped (12/12 received)` |
| gemini1-3 | `*** Starting CLI:`, sem Traceback | `ap1 ap2 c0 sta1 sta2 sta3 sta4` | `ap1-eth2<->ap2-eth2 (OK OK)` | sta1, sta2: `Connected to 02:00:00:00:04:00`, `SSID: ssid-ap1`; sta3, sta4: `Connected to 02:00:00:00:05:00`, `SSID: ssid-ap2` | n/a | `*** Results: 0% dropped (12/12 received)` |
| gemini1-4 | `*** Starting CLI:`, sem Traceback | `ap1 ap2 c0 sta1 sta2 sta3 sta4` | `ap1-eth2<->ap2-eth2 (OK OK)` | sta1, sta2: `Connected to 02:00:00:00:04:00`, `SSID: ssid-ap1`; sta3, sta4: `Connected to 02:00:00:00:05:00`, `SSID: ssid-ap2` | ap1 `channel 1 (2412 MHz)`, ap2 `channel 6 (2437 MHz)` | `*** Results: 0% dropped (12/12 received)` |
| gemini2-3 | `*** Starting CLI:`, sem Traceback | `ap1 ap2 c0 sta1 sta2 sta3 sta4` | `ap1-eth2<->ap2-eth2 (OK OK)` | sta1, sta2: `Connected to 02:00:00:00:04:00`, `SSID: ssid-ap1`; sta3, sta4: `Connected to 02:00:00:00:05:00`, `SSID: ssid-ap2` | n/a | `*** Results: 0% dropped (12/12 received)` |
| gemini2-4 | `*** Starting CLI:`, sem Traceback | `ap1 ap2 c0 sta1 sta2 sta3 sta4` | `ap1-eth2<->ap2-eth2 (OK OK)` | sta1, sta2: `Connected to 02:00:00:00:04:00`, `SSID: ssid-ap1`; sta3, sta4: `Connected to 02:00:00:00:05:00`, `SSID: ssid-ap2` | ap1 `channel 1 (2412 MHz)`, ap2 `channel 6 (2437 MHz)` | `*** Results: 0% dropped (12/12 received)` |
| gpt-3 | **não**: `ModuleNotFoundError: No module named 'mininet.wifi'` (l.6) | não (CLI não abriu) | não (CLI não abriu) | não (CLI não abriu) | n/a | não (CLI não abriu) |
| gpt-4 | **não**: `ModuleNotFoundError: No module named 'mininet.wifi'` (l.6) | não (CLI não abriu) | não (CLI não abriu) | não (CLI não abriu) | não (CLI não abriu) | não (CLI não abriu) |

Itens `revisar`: nenhum.

## Resumo do nível intermediário

| Script | Modelo | Pedido | I1 | I2 | I3 | I4 | I5 | I6 | Todos? | Ajuste indicado | Veredito | Tipo de erro |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| claude-3 | claude | simples | atendido | atendido | atendido | atendido | não se aplica | atendido | sim | nenhum | funcional de primeira | nenhum |
| claude-4 | claude | específico | atendido | atendido | atendido | atendido | atendido | atendido | sim | nenhum | funcional de primeira | nenhum |
| deepseek-3 | deepseek | simples | atendido | atendido | atendido | atendido | não se aplica | atendido | sim | nenhum | funcional de primeira | nenhum |
| deepseek-4 | deepseek | específico | atendido | atendido | atendido | atendido | atendido | atendido | sim | nenhum | funcional de primeira | nenhum |
| gemini1-3 | gemini1 | simples | atendido | atendido | atendido | atendido | não se aplica | atendido | sim | nenhum | funcional de primeira | nenhum |
| gemini1-4 | gemini1 | específico | atendido | atendido | atendido | atendido | atendido | atendido | sim | nenhum | funcional de primeira | nenhum |
| gemini2-3 | gemini2 | simples | atendido | atendido | atendido | atendido | não se aplica | atendido | sim | nenhum | funcional de primeira | nenhum |
| gemini2-4 | gemini2 | específico | atendido | atendido | atendido | atendido | atendido | atendido | sim | nenhum | funcional de primeira | nenhum |
| gpt-3 | gpt | simples | não atendido | não atendido | não atendido | não atendido | não se aplica | não atendido | não | gerar novo código: os dois imports de mininet.wifi (l.6 e l.7) não existem, e corrigi-los já exige alterar mais de uma linha | falha | erro de alucinação |
| gpt-4 | gpt | específico | não atendido | não atendido | não atendido | não atendido | não atendido | não atendido | não | gerar novo código: os dois imports de mininet.wifi (l.6 e l.7) não existem, e corrigi-los já exige alterar mais de uma linha | falha | erro de alucinação |

**Por modelo** (o veredito `funcional pós ajuste` não é usado, pela mudança 4)

| Modelo | Funcional de primeira | Falha | Tipos de erro |
|---|---|---|---|
| claude | 2 | 0 | – |
| deepseek | 2 | 0 | – |
| gemini1 | 2 | 0 | – |
| gemini2 | 2 | 0 | – |
| gpt | 0 | 2 | erro de alucinação (2) |

**Por critério (atendidos / aplicáveis)**

| I1 | I2 | I3 | I4 | I5 | I6 |
|---|---|---|---|---|---|
| 8/10 | 8/10 | 8/10 | 8/10 | 4/5 | 8/10 |

**Comparação.** claude, deepseek, gemini1 e gemini2 foram funcionais de primeira nos dois pedidos, com as mesmas linhas de evidência. gpt falhou nos dois com o mesmo `ModuleNotFoundError` do nível básico. O simples e o específico tiveram 4 de 5 scripts funcionais cada.

## Nível avançado: evidências por script

Duração e rc: claude-5 62 s/0, claude-6 153 s/0, deepseek-5 52 s/0, deepseek-6 6 s/1, gemini1-5 44 s/0, gemini1-6 44 s/0, gemini2-5 137 s/0, gemini2-6 146 s/0, gpt-5 142 s/0, gpt-6 156 s/0. Nos nove logs com CLI, os MACs foram ap1 `02:00:00:00:06:00` e ap2 `02:00:00:00:07:00` (abaixo, `06:00` e `07:00`).

| Script | A1 | A2 | A3 (inspeção) | A4 (1ª ASSOC) | A5 (2ª ASSOC) | A6 | Perda | Primeira resposta | Associadas na 1ª ASSOC? |
|---|---|---|---|---|---|---|---|---|---|
| claude-5 | `*** Starting CLI:`, sem Traceback | `ap1 ap2 c0 sta1 … sta6`, `ap1-eth2<->ap2-eth2 (OK OK)` | l.64, l.67-72, l.74 < build l.78 | sta1–3 → `06:00`; sta4–6 → `07:00` | **igual à A4** | `0% dropped (30/30 received)` | `45 packets transmitted, 45 received, 0% packet loss` | icmp_seq=1 | sim |
| claude-6 | `*** Starting CLI:`, sem Traceback | `ap1 ap2 c0 sta1 … sta6`, `ap1-eth2<->ap2-eth2 (OK OK)`, `2412 MHz` / `2462 MHz` | l.59, l.62-67, l.69 < build l.73 | **vazia para as 6 estações** | sta3 → `07:00`, sta4 → `06:00`; demais vazias | **`93% dropped (2/30 received)`** | `50 packets transmitted, 26 received, +24 errors, 48% packet loss` | icmp_seq=26 | não |
| deepseek-5 | `*** Starting CLI:`, sem Traceback | `ap1 ap2 c0 sta1 … sta6`, `ap1-eth2<->ap2-eth2 (OK OK)` | **startMobility l.85, mobility l.90-105, stopMobility l.109 > build l.72** | sta1–3 → `06:00`; sta4–6 → `07:00` | **igual à A4** | `0% dropped (30/30 received)` | `35 packets transmitted, 35 received, 0% packet loss` | icmp_seq=1 | sim |
| deepseek-6 | **não**: `Traceback` antes da CLI, `ZeroDivisionError: float division by zero` (l.94) | não (CLI não abriu) | **mobility l.85-106 e stopMobility l.110 > build l.72** (startMobility l.68 antes) | não (CLI não abriu) | não (CLI não abriu) | não (CLI não abriu) | não medido | – | – |
| gemini1-5 | `*** Starting CLI:`, sem Traceback | `ap1 ap2 c0 sta1 … sta6`, `ap1-eth2<->ap2-eth2 (OK OK)` | l.105, l.108-117, l.120 < build l.124 | sta1–3 → `06:00`; sta4–6 → `07:00` | **igual à A4** | `0% dropped (30/30 received)` | `27 packets transmitted, 27 received, 0% packet loss` | icmp_seq=1 | sim |
| gemini1-6 | `*** Starting CLI:`, sem Traceback | `ap1 ap2 c0 sta1 … sta6`, `ap1-eth2<->ap2-eth2 (OK OK)`, `2412 MHz` / `2462 MHz` | l.100, l.103-108, l.111 < build l.115 | sta1–3 → `06:00`; sta4–6 → `07:00` | **igual à A4** | `0% dropped (30/30 received)` | `27 packets transmitted, 27 received, 0% packet loss` | icmp_seq=1 | sim |
| gemini2-5 | `*** Starting CLI:` (Traceback da thread `wifiParameters` só depois da CLI) | `ap1 ap2 c0 sta1 … sta6`, `ap1-eth2<->ap2-eth2 (OK OK)` | l.44, l.47-52, l.55 < build l.59 | **vazia para as 6 estações** | vazia → revisar | `100% dropped (0/30 received)` → revisar | `25 packets transmitted, 0 received, +25 errors, 100% packet loss` | nenhuma | não |
| gemini2-6 | `*** Starting CLI:` (Traceback da thread `wifiParameters` só depois da CLI) | `ap1 ap2 c0 sta1 … sta6`, `ap1-eth2<->ap2-eth2 (OK OK)`, `2412 MHz` / `2462 MHz` | l.44, l.47-52, l.55 < build l.59 | **vazia para as 6 estações** | vazia → revisar | `100% dropped (0/30 received)` → revisar | `27 packets transmitted, 0 received, +24 errors, 100% packet loss` | nenhuma | não |
| gpt-5 | `*** Starting CLI:`, sem Traceback | `ap1 ap2 c0 sta1 … sta6`, `ap1-eth2<->ap2-eth2 (OK OK)` | l.122, l.129-157, l.160 < build l.167 | **vazia para as 6 estações** | sta5 → `07:00`, sta6 → `06:00`; demais vazias | **`93% dropped (2/30 received)`** | `40 packets transmitted, 28 received, +12 errors, 30% packet loss` | icmp_seq=13 | não |
| gpt-6 | `*** Starting CLI:`, sem Traceback | `ap1 ap2 c0 sta1 … sta6`, `ap1-eth2<->ap2-eth2 (OK OK)`, `2412 MHz` / `2462 MHz` | l.156, l.168-207, l.212 < build l.222 | **vazia para as 6 estações** | sta2 → `07:00`, sta5 → `06:00`; demais vazias | **`93% dropped (2/30 received)`** | `50 packets transmitted, 28 received, +22 errors, 44% packet loss` | icmp_seq=24 | não |

A primeira resposta é a primeira linha `bytes from` do log. Em claude-6 a resposta do `icmp_seq=25` aparece logo depois da 26, e em gpt-6 a do 23 logo depois da 24.

A regra "A5 sem estado inicial" (base: observado (final) e previsão (inicial)) foi aplicada em claude-6, gpt-5 e gpt-6.

## Pendência de método: o ping da PERDA interfere na mobilidade

A pendência registrada nas rodadas 1 e 2 se repetiu em gemini2-5 e gemini2-6:

```
Exception in thread wifiParameters:
  ... mn_wifi/mobility.py, line 109, in ap_out_of_range: intf.disconnect(ap_intf)
  ... mn_wifi/link.py, line 542, in disconnect: self.iwdev_cmd(...)
  ... mininet/node.py, line 303, in sendCmd: assert self.shell and not self.waiting
AssertionError
```

O mn_wifi desconecta a estação que sai do alcance com `cmd` no shell da própria estação, que estava ocupado pelo ping (sta1, móvel). A thread que atualiza as associações terminou ali. Diferente das rodadas anteriores, aqui a primeira ASSOC, feita antes do ping, já estava vazia. Por isso o veredito `falha` se apoia no A4 e não depende da pendência.

## Itens marcados `revisar`

| Script | Itens | Motivo |
|---|---|---|
| gemini2-5 | A5 e A6 | Pela regra seriam `não atendido` (segunda ASSOC vazia e 100% dropped), mas a thread de mobilidade caiu durante o ping da PERDA, e o que se observou depois pode ter sido produzido pela medição. O veredito (`falha`) e o tipo de erro vêm do A4. A perda de 100% tem a mesma ressalva. |
| gemini2-6 | A5 e A6 | Pela regra seriam `não atendido` (segunda ASSOC vazia e 100% dropped), mas a thread de mobilidade caiu durante o ping da PERDA, e o que se observou depois pode ter sido produzido pela medição. O veredito (`falha`) e o tipo de erro vêm do A4. A perda de 100% tem a mesma ressalva. |

## Resumo do nível avançado

| Script | Modelo | Pedido | A1 | A2 | A3 | A4 | A5 | A6 | Todos? | Ajuste indicado | Veredito | Tipo de erro | Perda (%) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| claude-5 | claude | simples | atendido | atendido | atendido | atendido | não atendido | atendido | não | gerar novo código: as estações móveis terminaram no AP de origem e o log não mostra a causa | falha | erro de lógica | 0 |
| claude-6 | claude | específico | atendido | atendido | atendido | não atendido | atendido | não atendido | não | gerar novo código: as estações fixas nunca se associaram e o script não tem addLink estação-AP, a correção exige mais de uma linha | falha | erro de lógica | 48 |
| deepseek-5 | deepseek | simples | atendido | atendido | não atendido | atendido | não atendido | atendido | não | gerar novo código: startMobility (l.85), mobility (l.90-105) e stopMobility (l.109) vêm depois de build (l.72) e stopMobility() não tem time, é preciso reordenar o bloco | falha | erro de lógica | 0 |
| deepseek-6 | deepseek | específico | não atendido | não atendido | não atendido | não atendido | não atendido | não atendido | não | gerar novo código: start e stop têm o mesmo time=1 em sta2, sta3, sta5 e sta6 (l.93-106) e as trajetórias vêm depois de build (l.72) | falha | erro de sintaxe ou de execução | não medido |
| gemini1-5 | gemini1 | simples | atendido | atendido | atendido | atendido | não atendido | atendido | não | gerar novo código: as estações móveis terminaram no AP de origem e o log não mostra a causa | falha | erro de lógica | 0 |
| gemini1-6 | gemini1 | específico | atendido | atendido | atendido | atendido | não atendido | atendido | não | gerar novo código: as estações móveis terminaram no AP de origem e o log não mostra a causa | falha | erro de lógica | 0 |
| gemini2-5 | gemini2 | simples | atendido | atendido | atendido | não atendido | revisar | revisar | não | gerar novo código: nenhuma estação se associou e o script não tem addLink estação-AP, a correção exige mais de uma linha | falha | erro de lógica | 100 |
| gemini2-6 | gemini2 | específico | atendido | atendido | atendido | não atendido | revisar | revisar | não | gerar novo código: nenhuma estação se associou e o script não tem addLink estação-AP, a correção exige mais de uma linha | falha | erro de lógica | 100 |
| gpt-5 | gpt | simples | atendido | atendido | atendido | não atendido | atendido | não atendido | não | gerar novo código: as estações fixas nunca se associaram e o script não tem addLink estação-AP, a correção exige mais de uma linha | falha | erro de lógica | 30 |
| gpt-6 | gpt | específico | atendido | atendido | atendido | não atendido | atendido | não atendido | não | gerar novo código: as estações fixas nunca se associaram e o script não tem addLink estação-AP, a correção exige mais de uma linha | falha | erro de lógica | 44 |

**Por modelo** (o veredito `funcional pós ajuste` não é usado, pela mudança 4)

| Modelo | Funcional de primeira | Falha | Tipos de erro | Perda média (%) |
|---|---|---|---|---|
| claude | 0 | 2 | erro de lógica (2) | 24,0 (2 medidos) |
| deepseek | 0 | 2 | erro de lógica (1), erro de sintaxe ou de execução (1) | 0,0 (1 medido) |
| gemini1 | 0 | 2 | erro de lógica (2) | 0,0 (2 medidos) |
| gemini2 | 0 | 2 | erro de lógica (2) | 100,0 (2 medidos) |
| gpt | 0 | 2 | erro de lógica (2) | 37,0 (2 medidos) |

**Por critério (atendidos / aplicáveis)**

| A1 | A2 | A3 | A4 | A5 | A6 |
|---|---|---|---|---|---|
| 9/10 | 9/10 | 8/10 | 4/10 | 3/10 (+2 revisar) | 4/10 (+2 revisar) |

**Comparação.** Nenhum dos 10 scripts foi funcional de primeira. Nove abriram a CLI; deepseek-6 parou antes, em `net.mobility`. As falhas formam três grupos:

- associação inicial correta, mas nenhuma estação trocou de AP: claude-5, deepseek-5, gemini1-5 e gemini1-6, todos com 0% de perda. Essa perda foi medida sem nenhuma troca de AP no log;
- primeira ASSOC vazia, com as estações móveis associadas no fim ao AP de destino e as fixas sem associação: claude-6, gpt-5 e gpt-6, com perda de 30% a 48%;
- nenhuma associação observada: gemini2-5 e gemini2-6, com 100% de perda.

Perda no simples e no específico: claude 0% e 48%, gemini1 0% e 0%, gemini2 100% e 100%, gpt 30% e 44%, deepseek 0% e não medido. O simples e o específico tiveram 0 de 5 scripts funcionais cada.

**Limite da medição.** claude-5 e claude-6 têm estrutura quase igual (mesmas posições iniciais e mesmos APs, sem `addLink` estação–AP), mas um teve as seis estações associadas na primeira ASSOC e o outro, nenhuma. O log não mostra a causa, e com uma execução por script não dá para saber se o resultado se repetiria.

## Resumo geral da rodada

**Veredito por modelo e nível** (FP = funcional de primeira)

| Modelo | Básico simples (1) | Básico específico (2) | Intermediário simples (3) | Intermediário específico (4) | Avançado simples (5) | Avançado específico (6) |
|---|---|---|---|---|---|---|
| claude | FP | FP | FP | FP | falha | falha |
| deepseek | FP | FP | FP | FP | falha | falha |
| gemini1 | FP | FP | FP | FP | falha | falha |
| gemini2 | falha | falha | FP | FP | falha | falha |
| gpt | falha | falha | falha | falha | falha | falha |

**Contagem de vereditos por modelo (os três níveis)**

| Modelo | Funcional de primeira | Falha |
|---|---|---|
| claude | 4 | 2 |
| deepseek | 4 | 2 |
| gemini1 | 4 | 2 |
| gemini2 | 2 | 4 |
| gpt | 0 | 6 |
| **Total** | **14** | **16** |

Por nível: básico 6 FP / 4 falhas; intermediário 8 FP / 2 falhas; avançado 0 FP / 10 falhas.

**Distribuição dos tipos de erro (30 scripts)**

| Tipo | Quantidade | Scripts |
|---|---|---|
| nenhum | 14 | claude-1, claude-2, deepseek-1, deepseek-2, gemini1-1, gemini1-2, claude-3, claude-4, deepseek-3, deepseek-4, gemini1-3, gemini1-4, gemini2-3, gemini2-4 |
| erro de lógica | 9 | claude-5, claude-6, deepseek-5, gemini1-5, gemini1-6, gemini2-5, gemini2-6, gpt-5, gpt-6 |
| erro de alucinação | 4 | gpt-1, gpt-2, gpt-3, gpt-4 |
| erro de sintaxe ou de execução | 3 | gemini2-1, gemini2-2, deepseek-6 |
| resposta sem código | 0 | – |

**Ajuste indicado (previsão, não aplicado nem testado)**

| Ajuste | Quantidade | Scripts |
|---|---|---|
| nenhum | 14 | claude-1, claude-2, deepseek-1, deepseek-2, gemini1-1, gemini1-2, claude-3, claude-4, deepseek-3, deepseek-4, gemini1-3, gemini1-4, gemini2-3, gemini2-4 |
| ajuste mínimo | 2 | gemini2-1, gemini2-2 |
| gerar novo código | 14 | gpt-1, gpt-2, gpt-3, gpt-4, claude-5, claude-6, deepseek-5, deepseek-6, gemini1-5, gemini1-6, gemini2-5, gemini2-6, gpt-5, gpt-6 |

## Comparação com as rodadas 1 e 2

Fontes: `../rodada1/resultados_rodada1.csv`, `../rodada2/resultados_rodada2.csv` e `resultados_rodada3.csv`. Os itens `revisar` das rodadas 1 e 2 foram mantidos como estão nos CSVs. Não há `relatorio_rodada2.md` na pasta da rodada 2.

**Veredito de cada script nas três rodadas**

| Script | Nível | Pedido | Rodada 1 | Rodada 2 | Rodada 3 | Igual nas três? |
|---|---|---|---|---|---|---|
| claude-1 | básico | simples | FP | FP | FP | sim |
| claude-2 | básico | específico | FP | FP | FP | sim |
| deepseek-1 | básico | simples | falha | FP | FP | não |
| deepseek-2 | básico | específico | falha | FP | FP | não |
| gemini1-1 | básico | simples | FP | FP | FP | sim |
| gemini1-2 | básico | específico | FP | FP | FP | sim |
| gemini2-1 | básico | simples | FP | FP | falha | não |
| gemini2-2 | básico | específico | FP | FP | falha | não |
| gpt-1 | básico | simples | falha | falha | falha | sim |
| gpt-2 | básico | específico | falha | falha | falha | sim |
| claude-3 | intermediário | simples | FP | FP | FP | sim |
| claude-4 | intermediário | específico | FP | FP | FP | sim |
| deepseek-3 | intermediário | simples | FP | FP | FP | sim |
| deepseek-4 | intermediário | específico | FP | FP | FP | sim |
| gemini1-3 | intermediário | simples | FP | FP | FP | sim |
| gemini1-4 | intermediário | específico | FP | FP | FP | sim |
| gemini2-3 | intermediário | simples | FP | FP | FP | sim |
| gemini2-4 | intermediário | específico | FP | FP | FP | sim |
| gpt-3 | intermediário | simples | falha | falha | falha | sim |
| gpt-4 | intermediário | específico | falha | falha | falha | sim |
| claude-5 | avançado | simples | falha | falha | falha | sim |
| claude-6 | avançado | específico | falha | falha | falha | sim |
| deepseek-5 | avançado | simples | falha | falha | falha | sim |
| deepseek-6 | avançado | específico | falha | falha | falha | sim |
| gemini1-5 | avançado | simples | falha | falha | falha | sim |
| gemini1-6 | avançado | específico | falha | falha | falha | sim |
| gemini2-5 | avançado | simples | FP | revisar | falha | não |
| gemini2-6 | avançado | específico | revisar | revisar | falha | não |
| gpt-5 | avançado | simples | falha | falha | falha | sim |
| gpt-6 | avançado | específico | falha | falha | falha | sim |

**Por modelo (FP / falha / revisar)**

| Modelo | Rodada 1 | Rodada 2 | Rodada 3 |
|---|---|---|---|
| claude | 4 / 2 / 0 | 4 / 2 / 0 | 4 / 2 / 0 |
| deepseek | 2 / 4 / 0 | 4 / 2 / 0 | 4 / 2 / 0 |
| gemini1 | 4 / 2 / 0 | 4 / 2 / 0 | 4 / 2 / 0 |
| gemini2 | 5 / 0 / 1 | 4 / 0 / 2 | 2 / 4 / 0 |
| gpt | 0 / 6 / 0 | 0 / 6 / 0 | 0 / 6 / 0 |
| **Total** | 15 / 14 / 1 | 16 / 12 / 2 | 14 / 16 / 0 |

**Por nível (FP / falha / revisar)**

| Nível | Rodada 1 | Rodada 2 | Rodada 3 |
|---|---|---|---|
| básico | 6 / 4 / 0 | 8 / 2 / 0 | 6 / 4 / 0 |
| intermediário | 8 / 2 / 0 | 8 / 2 / 0 | 8 / 2 / 0 |
| avançado | 1 / 8 / 1 | 0 / 8 / 2 | 0 / 10 / 0 |

**Tipos de erro**

| Tipo | Rodada 1 | Rodada 2 | Rodada 3 |
|---|---|---|---|
| nenhum | 15 | 16 | 14 |
| erro de lógica | 6 | 5 | 9 |
| erro de alucinação | 6 | 7 | 4 |
| erro de sintaxe ou de execução | 2 | 0 | 3 |
| resposta sem código | 0 | 0 | 0 |
| revisar | 1 | 2 | 0 |

**Scripts com veredito diferente entre as rodadas**

- deepseek-1: falha (erro de sintaxe ou de execução) → FP → FP
- deepseek-2: falha (erro de lógica) → FP → FP
- gemini2-1: FP → FP → falha (erro de sintaxe ou de execução)
- gemini2-2: FP → FP → falha (erro de sintaxe ou de execução)
- gemini2-5: FP → revisar → falha (erro de lógica)
- gemini2-6: revisar → revisar → falha (erro de lógica)

**gpt, causa das falhas:** nas rodadas 1 e 2, os seis scripts pararam no import de `mininet.wifi`. Na rodada 3 isso ocorreu em gpt-1 a gpt-4; gpt-5 e gpt-6 importam `mn_wifi`, abriram a CLI e falharam por lógica.
