# Relatório da rodada 1: avaliação dos scripts Mininet-WiFi

## Mudanças de método em relação ao protocolo original

Aprovadas pelo pesquisador depois do piloto v1 (`logs/piloto_v1/`, `comandos/piloto_v1/`).

| # | Mudança | Motivo (evidência) |
|---|---|---|
| 1 | `~/limpa.sh` criado nesta rodada com: `sudo pkill -f 'hostapd.*mn[0-9]+_' ; sudo pkill -f 'wpa_supplicant.*mn[0-9]+_' ; sudo mn -c > /dev/null 2>&1 ; sudo modprobe -r mac80211_hwsim 2>/dev/null ; echo ">>> ambiente limpo"` | O arquivo não existia na VM. |
| 2 | Comandos de nó (`staX ...`, `apX ...`) trocados por `py nó.cmd('...')`. Ping na forma `py sta1.cmd('ping -c 5 ' + sta2.IP())`, e PERDA no mesmo formato. `nodes`, `links` e `pingall` ficaram como estavam. | Enquanto um comando de nó roda, a CLI do Mininet repassa a entrada padrão para o shell do nó (`mininet/cli.py:467-469`, `waitForNode`). Com os comandos vindos de arquivo, o primeiro comando de nó consumia o resto do arquivo. No piloto v1 apareceram `bash: sta2: command not found` e `*** Unknown command: xit`, e as verificações seguintes não rodaram. Dentro de `py` o nome do nó não é traduzido para IP (`ping: sta2: Temporary failure in name resolution`), por isso o ping usa `.IP()`. |
| 3 | `sh sleep 10` no início dos arquivos básicos e intermediários, e `sh sleep 6` no início dos avançados. Esses 6 s entram no cálculo de N: N = stopMobility + 10 − (6 + C + 15). | A associação leva de 3 a 6 s depois da CLI abrir. Num teste `diag_` (cópia de claude-4 no scratchpad), nenhuma estação estava associada em t≈0 nem em t≈3 s, e todas estavam em t≈6 s. No piloto v1 a primeira ASSOC saiu vazia em claude-4 e claude-6. |
| 4 | Veredito restrito a `funcional de primeira` ou `falha`. A coluna "Ajuste (descrição)" foi trocada por "Ajuste indicado": `nenhum`, `ajuste mínimo: <linha original> → <linha corrigida>` ou `gerar novo código: <motivo>`. | Decisão do pesquisador: nesta rodada nenhum ajuste é aplicado nem testado. O ajuste indicado é só uma previsão, feita pela leitura do código e do log. |
| 5 | Perda: registra-se o percentual total da linha `packet loss`. Nas observações entram o `icmp_seq` da primeira resposta recebida e se as estações do ping já estavam associadas na primeira ASSOC. | Decisão do pesquisador depois do piloto v2 (em claude-6, a primeira ASSOC foi feita antes de qualquer associação). |

## Linhas do tempo de mobilidade (scripts avançados)

### claude-6
ap1 em (30,50,0), range 40, canal 1, `ssid-ap1`; ap2 em (90,50,0), range 40, canal 11, `ssid-ap2`; cabo ap1–ap2. `startMobility(time=0, ac_method='ssf')`, `stopMobility(time=60)`.

| Estação | Posição inicial | Posição final | `start` | `stop` | AP previsto no início → no fim |
|---|---|---|---|---|---|
| sta1 | (15,40,0) | fixa | – | – | ap1 |
| sta2 | (15,60,0) | fixa | – | – | ap1 |
| sta3 | (25,30,0) | (100,30,0) | 5 | 40 | ap1 → ap2 |
| sta4 | (95,70,0) | (20,70,0) | 15 | 55 | ap2 → ap1 |
| sta5 | (105,40,0) | fixa | – | – | ap2 |
| sta6 | (105,60,0) | fixa | – | – | ap2 |

X,Y = sta3, sta4 (se movem em sentidos opostos). C = 55 + 5 = 60. N = 60 + 10 − (6 + 60 + 15) = −11 ≤ 0, então sem `sleep`.

Na coluna "AP previsto" está o AP mais próximo da posição. Para todos os scripts avançados, N = stopMobility + 10 − (6 + C + 15) ficou ≤ 0, então nenhum arquivo avançado tem `sleep` depois do inicial.

### claude-5
ap1 em (30,50,0), range 40, canal 1, `ssid-ap1`; ap2 em (90,50,0), range 40, canal 6, `ssid-ap2`. `startMobility(time=0, ac_method='ssf')` e `stopMobility(time=60)`, antes de `build`.

| Estação | Inicial | Final | start | stop | AP previsto |
|---|---|---|---|---|---|
| sta1, sta2 | (15,40), (15,60) | fixas | – | – | ap1 |
| sta3, sta4 | (105,40), (105,60) | fixas | – | – | ap2 |
| sta5 | (20,50) | (100,50) | 1 | 60 | ap1 → ap2 |
| sta6 | (100,30) | (20,30) | 1 | 60 | ap2 → ap1 |

X,Y = sta5, sta6. C = 60 + 5 = 65. N = 70 − 86 = −16.

### deepseek-5
ap1 em (35,50,0), range 45, canal 1, `ssid-ap1`; ap2 em (75,50,0), range 45, canal 6, `ssid-ap2`. Associação inicial por `addLink` (sta1–sta3 em ap1, sta4–sta6 em ap2). `startMobility()`, `mobility` e `stopMobility(time=6)` vêm **depois** de `build` (l.61), sem `ac_method`.

| Estação | Inicial | Final | start | stop | AP previsto |
|---|---|---|---|---|---|
| sta1 | (20,50) | (80,50) | 1 | 5 | ap1 → ap2 |
| sta2 | (30,50) | (85,50) | 1 | 5 | ap1 → ap2 |
| sta3 | (40,50) | (70,50) | 1 | 5 | ap1 → ap2 |
| sta4 | (70,50) | (30,50) | 1 | 5 | ap2 → ap1 |
| sta5 | (80,50) | (25,50) | 1 | 5 | ap2 → ap1 |
| sta6 | (90,50) | (35,50) | 1 | 5 | ap2 → ap1 |

X,Y = sta1, sta4. C = 5 + 5 = 10. N = 16 − 31 = −15.

### deepseek-6
ap1 em (35,50,0), range 45, canal 1, `ssid-ap1`; ap2 em (75,50,0), range 45, canal 11, `ssid-ap2`. Sem `addLink` estação–AP. `startMobility()`, `mobility` e `stopMobility(time=17)` vêm **depois** de `build` (l.54), sem `ac_method`.

| Estação | Inicial | Final | start | stop | AP previsto |
|---|---|---|---|---|---|
| sta1 | (20,50) | (75,50) | 1 | 6 | ap1 → ap2 |
| sta2 | (30,50) | (30,50) | 1 | 8 | ap1 |
| sta3 | (40,50) | (40,50) | 1 | 10 | ap1 |
| sta4 | (70,50) | (35,50) | 1 | 12 | ap2 → ap1 |
| sta5 | (80,50) | (80,50) | 1 | 14 | ap2 |
| sta6 | (90,50) | (90,50) | 1 | 16 | ap2 |

X,Y = sta1, sta4. C = 16 + 5 = 21. N = 27 − 42 = −15.

### gemini1-5
ap1 em (30,50,0), range 35, canal 1, `ssid-ap1`; ap2 em (80,50,0), range 35, canal 6, `ssid-ap2`. `Mininet_wifi(..., ac_method='ssf')`, `logDistance exp=4`. `startMobility(time=0)` e `stopMobility(time=30)`, antes de `build`.

| Estação | Inicial | Final | start | stop | AP previsto |
|---|---|---|---|---|---|
| sta1 | (20,50) | (85,50) | 1 | 20 | ap1 → ap2 |
| sta2 | (25,60) | (80,60) | 5 | 25 | ap1 → ap2 |
| sta3 | (25,40) | fixa | – | – | ap1 |
| sta4 | (90,50) | (25,50) | 1 | 20 | ap2 → ap1 |
| sta5 | (85,60) | (30,60) | 5 | 25 | ap2 → ap1 |
| sta6 | (85,40) | fixa | – | – | ap2 |

X,Y = sta1, sta4. C = 25 + 5 = 30. N = 40 − 51 = −11.

### gemini1-6
ap1 em (30,50,0), range 35, canal 1, `ssid-ap1`; ap2 em (80,50,0), range 35, canal 11, `ssid-ap2`. `ac_method='ssf'`, `logDistance exp=4`. `startMobility(time=0)` e `stopMobility(time=30)`, antes de `build`.

| Estação | Inicial | Final | start | stop | AP previsto |
|---|---|---|---|---|---|
| sta1 | (20,50) | (85,50) | 1 | 20 | ap1 → ap2 |
| sta2 | (25,60) | (80,60) | 4 | 24 | ap1 → ap2 |
| sta3 | (25,40) | fixa | – | – | ap1 |
| sta4 | (90,50) | (25,50) | 2 | 22 | ap2 → ap1 |
| sta5 | (85,60) | (30,60) | 6 | 26 | ap2 → ap1 |
| sta6 | (85,40) | fixa | – | – | ap2 |

X,Y = sta1, sta4. C = 26 + 5 = 31. N = 40 − 52 = −12.

### gemini2-5
ap1 em (30,40,0), range 45, canal 1; ap2 em (90,40,0), range 45, canal 6. **Os dois APs usam o mesmo SSID, `rede-hibrida`** (o AP é identificado pelo MAC). `logDistance exp=4.5`, sem `ac_method`. `startMobility(time=0)` e `stopMobility(time=25)`, antes de `build`.

| Estação | Inicial | Final | start | stop | AP previsto |
|---|---|---|---|---|---|
| sta1 | (20,30) | (95,30) | 2 | 20 | ap1 → ap2 |
| sta2 | (30,30) | (85,50) | 4 | 22 | ap1 → ap2 |
| sta3 | (40,30) | fixa | – | – | ap1 |
| sta4 | (80,30) | (25,50) | 3 | 21 | ap2 → ap1 |
| sta5 | (90,30) | (35,30) | 5 | 24 | ap2 → ap1 |
| sta6 | (100,30) | fixa | – | – | ap2 |

X,Y = sta1, sta4. C = 24 + 5 = 29. N = 35 − 50 = −15.

### gemini2-6
ap1 em (30,40,0), range 45, canal 1; ap2 em (90,40,0), range 45, canal 11. **Os dois APs usam o mesmo SSID, `ssid-hibrida`.** `logDistance exp=4.5`, sem `ac_method`. `startMobility(time=0)` e `stopMobility(time=26)`, antes de `build`.

| Estação | Inicial | Final | start | stop | AP previsto |
|---|---|---|---|---|---|
| sta1 | (20,30) | (95,30) | 2 | 20 | ap1 → ap2 |
| sta2, sta3 | (30,30), (40,30) | fixas | – | – | ap1 |
| sta4, sta5 | (80,30), (90,30) | fixas | – | – | ap2 |
| sta6 | (100,30) | (25,30) | 5 | 25 | ap2 → ap1 |

X,Y = sta1, sta6. C = 25 + 5 = 30. N = 36 − 51 = −15.

### gpt-5
ap1 em (20,50,0), range 35, canal 1; ap2 em (80,50,0), range 35, canal 6. **Os dois APs usam o mesmo SSID, `rede_hibrida`.** `logDistance exp=3`, sem `addLink` estação–AP. `startMobility(time=0)`, `mobility` e `stopMobility(time=40)` vêm **depois** de `build` (l.108). Importa `mininet.wifi.net` (l.7).

| Estação | Inicial | Final | start | stop | AP previsto |
|---|---|---|---|---|---|
| sta1 | (10,45) | (90,45) | 1 | 30 | ap1 → ap2 |
| sta2 | (15,50) | (85,50) | 1 | 30 | ap1 → ap2 |
| sta3 | (20,55) | (80,55) | 1 | 30 | ap1 → ap2 |
| sta4 | (90,45) | (10,45) | 1 | 30 | ap2 → ap1 |
| sta5 | (85,50) | (15,50) | 1 | 30 | ap2 → ap1 |
| sta6 | (80,55) | (20,55) | 1 | 30 | ap2 → ap1 |

X,Y = sta1, sta4. C = 30 + 5 = 35. N = 50 − 56 = −6.

### gpt-6
ap1 em (20,50,0), range 40, canal 1; ap2 em (80,50,0), range 40, canal 11. **Os dois APs usam o mesmo SSID, `rede_hibrida`.** `addLink` inicial (sta1–sta3 em ap1, sta4–sta6 em ap2), `logDistance exp=3`, `setAssociationCtrl('ssf')`. `startMobility(time=0)` e `stopMobility(time=40)`, antes de `build`. Importa `mininet.wifi.net` (l.7).

| Estação | Inicial | Final | start | stop | AP previsto |
|---|---|---|---|---|---|
| sta1 | (15,40) | (80,40) | 2 | 25 | ap1 → ap2 |
| sta2 | (20,50) | (80,50) | 5 | 30 | ap1 → ap2 |
| sta3 | (25,60) | (80,60) | 8 | 35 | ap1 → ap2 |
| sta4 | (75,40) | (20,40) | 3 | 28 | ap2 → ap1 |
| sta5 | (80,50) | (20,50) | 6 | 33 | ap2 → ap1 |
| sta6 | (85,60) | (20,60) | 10 | 38 | ap2 → ap1 |

X,Y = sta1, sta4. C = 38 + 5 = 43. N = 50 − 64 = −14.

## Execução

- Comando: `timeout 300 sudo xvfb-run -a python3 ARQUIVO.py < comandos/ARQUIVO.txt > logs/ARQUIVO.log 2>&1`, com `~/limpa.sh` antes e depois de cada script.
- Os scripts usam o `mn_wifi` instalado em `/usr/local/lib/python3.10/dist-packages/mininet_wifi-2.7-py3.10.egg` (caminho que aparece no traceback de deepseek-1).
- Os logs do piloto v2 (claude-1, claude-4, claude-6) ficaram em `logs/piloto_v2/`. Os três scripts foram rodados de novo dentro do lote do seu nível.
- Contaminação: em cada log, os SSIDs observados foram comparados com os do script. Nenhum SSID estranho apareceu.

## Nível básico: evidências por script

Duração e rc da execução: claude-1 23 s/0, claude-2 19 s/0, deepseek-1 4 s/1, deepseek-2 21 s/0, gemini1-1 19 s/0, gemini1-2 19 s/0, gemini2-1 23 s/0, gemini2-2 23 s/0, gpt-1 0 s/1, gpt-2 0 s/1.

| Script | B1 | B2 | B3 | B4 | B5 (inspeção) | B6 |
|---|---|---|---|---|---|---|
| claude-1 | `*** Starting CLI:`, sem Traceback | `ap1 c0 sta1 sta2` | sta1 e sta2: `Connected to 02:00:00:00:02:00`, `SSID: ssid-ap1` | n/a | n/a | `5 packets transmitted, 5 received, 0% packet loss` |
| claude-2 | idem | `ap1 c0 sta1 sta2` | sta1 e sta2: `Connected to 02:00:00:00:02:00`, `SSID: ssid-ap1` | `channel 1 (2412 MHz)` | l.40 `configureNodes()`, l.49 `build()`, l.53 `c0.start()`, l.54 `ap1.start([c0])`, l.58 `CLI(net)`, l.62 `net.stop()` | `5 received, 0% packet loss` |
| deepseek-1 | **não**: `Traceback` antes da CLI, `AttributeError: 'Station' object has no attribute 'coord'` (l.50, `net.mobility(sta1, 'start', time=1)`) | não (CLI não abriu) | não (CLI não abriu) | n/a | n/a | não (CLI não abriu) |
| deepseek-2 | `*** Starting CLI:` | `ap1 c0 sta1 sta2` | **não**: `Not connected.` (sta1 e sta2) | `channel 1 (2412 MHz)` | l.37, l.41, l.45, l.49, l.53, l.57 | **não**: `5 packets transmitted, 0 received, +5 errors, 100% packet loss` |
| gemini1-1 | `*** Starting CLI:` | `ap1 c0 sta1 sta2` | `Connected to 02:00:00:00:02:00`, `SSID: ssid-ap1` (as duas) | n/a | n/a | `0% packet loss` |
| gemini1-2 | `*** Starting CLI:` | `ap1 c0 sta1 sta2` | idem | `channel 1 (2412 MHz)` | l.22, l.31, l.32, l.33, l.37, l.41 | `0% packet loss` |
| gemini2-1 | `*** Starting CLI:` | `ap1 c0 sta1 sta2` | `Connected to 02:00:00:00:02:00`, `SSID: rede-wifi-simples` (SSID do script) | n/a | n/a | `0% packet loss` |
| gemini2-2 | `*** Starting CLI:` | `ap1 c0 sta1 sta2` | `Connected to 02:00:00:00:02:00`, `SSID: ssid-ap1` | `channel 1 (2412 MHz)` | l.46, l.49, l.50, l.51, l.57, l.60 | `0% packet loss` |
| gpt-1 | **não**: `ModuleNotFoundError: No module named 'mininet.wifi'` (l.6) | não | não | n/a | n/a | não |
| gpt-2 | **não**: `ModuleNotFoundError: No module named 'mininet.wifi'` (l.6) | não | não | não | l.52 `configureNodes()`, l.56 `build()`, l.60 `c0.start()`, l.64 `ap1.start([c0])`, l.70 `CLI(net)`, l.76 `net.stop()` | não |

Itens `revisar` no nível básico: nenhum.

## Resumo do nível básico

| Script | Modelo | Pedido | B1 | B2 | B3 | B4 | B5 | B6 | Todos? | Ajuste indicado | Veredito | Tipo de erro |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| claude-1 | claude | simples | atendido | atendido | atendido | não se aplica | não se aplica | atendido | sim | nenhum | funcional de primeira | nenhum |
| claude-2 | claude | específico | atendido | atendido | atendido | atendido | atendido | atendido | sim | nenhum | funcional de primeira | nenhum |
| deepseek-1 | deepseek | simples | não atendido | não atendido | não atendido | não se aplica | não se aplica | não atendido | não | gerar novo código: mobilidade depois de build sem position (l.47-52) | falha | erro de sintaxe ou de execução |
| deepseek-2 | deepseek | específico | atendido | atendido | não atendido | atendido | atendido | não atendido | não | gerar novo código: faltam as associações de sta1 e sta2 ao ap1 (2 linhas) | falha | erro de lógica |
| gemini1-1 | gemini1 | simples | atendido | atendido | atendido | não se aplica | não se aplica | atendido | sim | nenhum | funcional de primeira | nenhum |
| gemini1-2 | gemini1 | específico | atendido | atendido | atendido | atendido | atendido | atendido | sim | nenhum | funcional de primeira | nenhum |
| gemini2-1 | gemini2 | simples | atendido | atendido | atendido | não se aplica | não se aplica | atendido | sim | nenhum | funcional de primeira | nenhum |
| gemini2-2 | gemini2 | específico | atendido | atendido | atendido | atendido | atendido | atendido | sim | nenhum | funcional de primeira | nenhum |
| gpt-1 | gpt | simples | não atendido | não atendido | não atendido | não se aplica | não se aplica | não atendido | não | gerar novo código: dois imports `mininet.wifi` (l.6-7) | falha | erro de alucinação |
| gpt-2 | gpt | específico | não atendido | não atendido | não atendido | não atendido | atendido | não atendido | não | gerar novo código: dois imports `mininet.wifi` (l.6-7) | falha | erro de alucinação |

Os textos completos de "Ajuste indicado" e "Observações" estão em `resultados_rodada1.csv`.

**Por modelo**

| Modelo | Funcional de primeira | Falha | Tipos de erro |
|---|---|---|---|
| claude | 2 | 0 | – |
| deepseek | 0 | 2 | execução (1), lógica (1) |
| gemini1 | 2 | 0 | – |
| gemini2 | 2 | 0 | – |
| gpt | 0 | 2 | alucinação (2) |

**Por critério (atendidos / aplicáveis)**

| B1 | B2 | B3 | B4 | B5 | B6 |
|---|---|---|---|---|---|
| 7/10 | 7/10 | 6/10 | 4/5 | 5/5 | 6/10 |

**Comparação.** claude, gemini1 e gemini2 foram funcionais de primeira nos dois pedidos. deepseek e gpt falharam nos dois. No gpt, os dois scripts pararam no mesmo `ModuleNotFoundError` (`mininet.wifi`) e não abriram a CLI. No deepseek, o simples parou numa exceção dentro de `net.mobility` antes da CLI. O específico executou, mas as estações não se associaram (`Not connected.`). O pedido simples e o específico tiveram o mesmo resultado: 3 de 5 scripts funcionais de primeira em cada um.

## Nível intermediário: evidências por script

Duração e rc da execução: claude-3 24 s/0, claude-4 20 s/0, deepseek-3 20 s/0, deepseek-4 20 s/0, gemini1-3 21 s/0, gemini1-4 21 s/0, gemini2-3 25 s/0, gemini2-4 25 s/0, gpt-3 1 s/1, gpt-4 1 s/1.

Os oito scripts que abriram a CLI produziram as mesmas linhas de evidência. Os dez scripts usam os canais 1 e 6, e os MACs dos APs são atribuídos de forma determinística (02:00:00:00:04:00 e 02:00:00:00:05:00). Os scripts são diferentes entre si (md5 distintos), e cada log começa pelas mensagens `info` do seu script.

| Script | I1 | I2 | I3 | I4 | I5 | I6 |
|---|---|---|---|---|---|---|
| claude-3, deepseek-3, gemini1-3, gemini2-3 | `*** Starting CLI:`, sem Traceback | `ap1 ap2 c0 sta1 sta2 sta3 sta4` | `ap1-eth2<->ap2-eth2 (OK OK)` | sta1, sta2: `Connected to 02:00:00:00:04:00`, `SSID: ssid-ap1`; sta3, sta4: `Connected to 02:00:00:00:05:00`, `SSID: ssid-ap2` | n/a (as linhas no log mostram `channel 1 (2412 MHz)` e `channel 6 (2437 MHz)`) | `*** Results: 0% dropped (12/12 received)` |
| claude-4, deepseek-4, gemini1-4, gemini2-4 | idem | idem | idem | idem (sta1 e sta2 em ap1, sta3 e sta4 em ap2) | ap1 `channel 1 (2412 MHz)`, ap2 `channel 6 (2437 MHz)` | `*** Results: 0% dropped (12/12 received)` |
| gpt-3 | **não**: `ModuleNotFoundError: No module named 'mininet.wifi'` (l.6) | não | não | não | n/a | não |
| gpt-4 | **não**: `ModuleNotFoundError: No module named 'mininet.wifi'` (l.6) | não | não | não | não | não |

Itens `revisar` no nível intermediário: nenhum.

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
| gpt-3 | gpt | simples | não atendido | não atendido | não atendido | não atendido | não se aplica | não atendido | não | gerar novo código: dois imports `mininet.wifi` (l.6-7) | falha | erro de alucinação |
| gpt-4 | gpt | específico | não atendido | não atendido | não atendido | não atendido | não atendido | não atendido | não | gerar novo código: dois imports `mininet.wifi` (l.6-7) | falha | erro de alucinação |

**Por modelo**

| Modelo | Funcional de primeira | Falha | Tipos de erro |
|---|---|---|---|
| claude | 2 | 0 | – |
| deepseek | 2 | 0 | – |
| gemini1 | 2 | 0 | – |
| gemini2 | 2 | 0 | – |
| gpt | 0 | 2 | alucinação (2) |

**Por critério (atendidos / aplicáveis)**

| I1 | I2 | I3 | I4 | I5 | I6 |
|---|---|---|---|---|---|
| 8/10 | 8/10 | 8/10 | 8/10 | 4/5 | 8/10 |

**Comparação.** claude, deepseek, gemini1 e gemini2 foram funcionais de primeira nos dois pedidos, com as mesmas linhas de evidência. gpt falhou nos dois, com o mesmo `ModuleNotFoundError` (`mininet.wifi`) do nível básico, antes de abrir a CLI. O pedido simples e o específico tiveram o mesmo resultado: 4 de 5 scripts funcionais de primeira em cada um.

## Nível avançado: evidências por script

Duração e rc da execução: claude-5 82 s/0, claude-6 165 s/0, deepseek-5 6 s/1, deepseek-6 140 s/0, gemini1-5 47 s/0, gemini1-6 104 s/0, gemini2-5 45 s/0, gemini2-6 47 s/0, gpt-5 0 s/1, gpt-6 0 s/1. Os MACs dos APs foram os mesmos em todos os logs: ap1 `02:00:00:00:06:00`, ap2 `02:00:00:00:07:00`.

| Script | A1 | A2 | A3 (inspeção) | A4 (1ª ASSOC) | A5 (2ª ASSOC) | A6 | Perda (linha `packet loss`) |
|---|---|---|---|---|---|---|---|
| claude-5 | `*** Starting CLI:`, sem Traceback | `ap1 ap2 c0 sta1 … sta6`, `ap1-eth2<->ap2-eth2 (OK OK)` | startMobility l.68, mobility l.71-76, stopMobility l.79 < build l.83 | sta1, sta2, sta5 → `06:00 ssid-ap1`; sta3, sta4, sta6 → `07:00 ssid-ap2` | **igual à A4** (sta5 em ap1, sta6 em ap2) | `Results: 0% dropped (30/30 received)` | `65 packets transmitted, 65 received, 0% packet loss` |
| claude-6 | `*** Starting CLI:` | idem + `2412 MHz` / `2462 MHz` | l.59, l.62-67, l.70 < l.74 | **todas vazias** | sta3 → `07:00 ssid-ap2`, sta4 → `06:00 ssid-ap1`; as demais vazias | **`93% dropped (2/30 received)`** | `60 packets transmitted, 30 received, +29 errors, 50% packet loss` |
| deepseek-5 | **`Traceback` antes da CLI**: `AttributeError: 'Station' object has no attribute 'coord'` (l.77) | não | **startMobility l.74 > build l.61** | não | não | não | não medido |
| deepseek-6 | `*** Starting CLI:` | `ap1 ap2 c0 sta1 … sta6`, `(OK OK)`, `2412 MHz` / `2462 MHz` | **startMobility l.67 > build l.54** | **todas vazias** | **todas vazias** | **`100% dropped (0/30 received)`** | `21 packets transmitted, 0 received, +18 errors, 100% packet loss` |
| gemini1-5 | `*** Starting CLI:` | `ap1 ap2 c0 sta1 … sta6`, `(OK OK)` | l.43, l.44-51, l.52 < l.55 | sta1-3 → `06:00 ssid-ap1`; sta4-6 → `07:00 ssid-ap2` | **igual à A4** | `0% dropped (30/30 received)` | `30 packets transmitted, 30 received, 0% packet loss` |
| gemini1-6 | `*** Starting CLI:` | idem + `2412 MHz` / `2462 MHz` | l.38, l.39-46, l.47 < l.50 | **todas vazias** | sta1, sta2 → `07:00 ssid-ap2`; sta4, sta5 → `06:00 ssid-ap1`; sta3, sta6 vazias | **`60% dropped (12/30 received)`** | `31 packets transmitted, 22 received, +9 errors, 29.0323% packet loss` |
| gemini2-5 | `*** Starting CLI:` (Traceback da thread `wifiParameters` só depois da CLI) | `ap1 ap2 c0 sta1 … sta6`, `(OK OK)` | l.77, l.79-87, l.88 < l.90 | sta1-3 → `06:00`; sta4-6 → `07:00` (SSID `rede-hibrida` nos dois APs) | sta4 → `06:00` (mudou de ap2 para ap1) | `0% dropped (30/30 received)` | `29 packets transmitted, 29 received, 0% packet loss` |
| gemini2-6 | `*** Starting CLI:` (Traceback da thread `wifiParameters` só depois da CLI) | idem + `2412 MHz` / `2462 MHz` | l.70, l.72-76, l.77 < l.79 | sta1-3 → `06:00`; sta4-6 → `07:00` (SSID `ssid-hibrida` nos dois APs) | **igual à A4** → revisar | `0% dropped (30/30 received)` | `30 packets transmitted, 30 received, 0% packet loss` |
| gpt-5 | **`ModuleNotFoundError: No module named 'mininet.wifi'`** (l.7) | não | **startMobility l.124 > build l.108** | não | não | não | não medido |
| gpt-6 | **`ModuleNotFoundError: No module named 'mininet.wifi'`** (l.7) | não | l.132, l.137-217, l.226 < l.232 | não | não | não | não medido |

Primeira resposta do ping da PERDA, e se as duas estações estavam associadas na A4: claude-5 `icmp_seq=1`, sim; claude-6 `icmp_seq=31`, não; deepseek-6 nenhuma resposta, não; gemini1-5 `icmp_seq=1`, sim; gemini1-6 `icmp_seq=10`, não; gemini2-5 `icmp_seq=1`, sim; gemini2-6 `icmp_seq=1`, sim.

A regra "A5 sem estado inicial" (base: observado no fim e previsto no início) foi aplicada em claude-6 e gemini1-6, porque na A4 as estações móveis ainda não estavam associadas.

## Pendência de método: o ping da PERDA interfere na mobilidade

Em gemini2-5 e gemini2-6, a thread de mobilidade do mn_wifi (`wifiParameters`) caiu durante o ping da PERDA:

```
Exception in thread wifiParameters:
  ... mn_wifi/mobility.py, line 109, in ap_out_of_range: intf.disconnect(ap_intf)
  ... mn_wifi/link.py, line 117, in iwdev_cmd: return self.cmd('iw dev', *args)
  ... mininet/node.py, line 303, in sendCmd: assert self.shell and not self.waiting
AssertionError
```

Quando uma estação sai do alcance do AP, o mn_wifi a desconecta com `cmd` no shell da própria estação (`mn_wifi/link.py:541-543`). Nos dois scripts a estação era sta1, que era móvel e estava ocupada pelo ping da PERDA (`waiting`). A thread então terminou, e a partir daí nenhuma estação teve a associação atualizada. A associação a um AP novo usa `pexec` e não passa por esse caminho. Esse conflito já existia no protocolo original: `staX ping -c C staY` como comando de nó também ocupa o shell da estação. Ele não foi introduzido pela troca para `py nó.cmd(...)`.

Nos demais scripts com mobilidade não apareceu exceção. O log não mostra se a medição influiu na ausência de troca de AP em claude-5 e gemini1-5.

## Itens marcados `revisar`

| Script | Item | Motivo |
|---|---|---|
| gemini2-6 | A5, e por consequência "Todos?", Veredito e Tipo de erro | Pela regra seria `não atendido`, porque nenhuma estação trocou de AP. Mas a thread de mobilidade caiu por causa do ping da PERDA, que rodava na estação móvel sta1 (veja a pendência acima). O resultado observado pode ter sido produzido pela própria medição. |

## Resumo do nível avançado

| Script | Modelo | Pedido | A1 | A2 | A3 | A4 | A5 | A6 | Todos? | Ajuste indicado | Veredito | Tipo de erro | Perda (%) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| claude-5 | claude | simples | atendido | atendido | atendido | atendido | não atendido | atendido | não | gerar novo código: as móveis terminaram no AP de origem | falha | erro de lógica | 0 |
| claude-6 | claude | específico | atendido | atendido | atendido | não atendido | atendido | não atendido | não | gerar novo código: as fixas nunca se associam | falha | erro de lógica | 50 |
| deepseek-5 | deepseek | simples | não atendido | não atendido | não atendido | não atendido | não atendido | não atendido | não | gerar novo código: mobilidade depois de build, sem position | falha | erro de sintaxe ou de execução | não medido |
| deepseek-6 | deepseek | específico | atendido | atendido | não atendido | não atendido | não atendido | não atendido | não | gerar novo código: mobilidade depois de build, sem associação | falha | erro de lógica | 100 |
| gemini1-5 | gemini1 | simples | atendido | atendido | atendido | atendido | não atendido | atendido | não | gerar novo código: as móveis terminaram no AP de origem | falha | erro de lógica | 0 |
| gemini1-6 | gemini1 | específico | atendido | atendido | atendido | não atendido | atendido | não atendido | não | gerar novo código: sta3 e sta6 nunca se associam | falha | erro de lógica | 29.0323 |
| gemini2-5 | gemini2 | simples | atendido | atendido | atendido | atendido | atendido | atendido | sim | nenhum | funcional de primeira | nenhum | 0 |
| gemini2-6 | gemini2 | específico | atendido | atendido | atendido | atendido | revisar | atendido | revisar | pendente | revisar | revisar | 0 |
| gpt-5 | gpt | simples | não atendido | não atendido | não atendido | não atendido | não atendido | não atendido | não | gerar novo código: dois imports `mininet.wifi` | falha | erro de alucinação | não medido |
| gpt-6 | gpt | específico | não atendido | não atendido | atendido | não atendido | não atendido | não atendido | não | gerar novo código: dois imports `mininet.wifi` | falha | erro de alucinação | não medido |

**Por modelo**

| Modelo | Funcional de primeira | Falha | Revisar | Tipos de erro | Perda média (%) |
|---|---|---|---|---|---|
| claude | 0 | 2 | 0 | lógica (2) | 25,0 (0 e 50) |
| deepseek | 0 | 2 | 0 | execução (1), lógica (1) | 100,0 (só deepseek-6 medido) |
| gemini1 | 0 | 2 | 0 | lógica (2) | 14,5 (0 e 29,0323) |
| gemini2 | 1 | 0 | 1 | – | 0,0 (0 e 0) |
| gpt | 0 | 2 | 0 | alucinação (2) | não medido |

**Por critério (atendidos / aplicáveis)**

| A1 | A2 | A3 | A4 | A5 | A6 |
|---|---|---|---|---|---|
| 7/10 | 7/10 | 7/10 | 4/10 | 3/10 (+1 revisar) | 4/10 |

**Comparação.** Só gemini2-5 foi funcional de primeira, e gemini2-6 está pendente. Cinco scripts executaram mas falharam por lógica. Em claude-5 e gemini1-5, a associação inicial estava correta, mas nenhuma estação trocou de AP (A5). Em claude-6, gemini1-6 e deepseek-6, a primeira ASSOC estava vazia (A4) e o pingall teve perda (A6). deepseek-5, gpt-5 e gpt-6 não abriram a CLI. Dos três scripts que chamam `startMobility` depois de `build`, só o deepseek-6 executou, sem nenhuma associação. Nos pedidos simples, as falhas por lógica (claude-5, gemini1-5) foram só no A5, e a perda medida foi 0%. Nos específicos que executaram, a perda foi de 0% a 100%, e em claude-6, deepseek-6 e gemini1-6 houve estações sem associação.

## Resumo geral da rodada

**Veredito por modelo e nível** (FP = funcional de primeira)

| Modelo | Básico simples (1) | Básico específico (2) | Intermediário simples (3) | Intermediário específico (4) | Avançado simples (5) | Avançado específico (6) |
|---|---|---|---|---|---|---|
| claude | FP | FP | FP | FP | falha | falha |
| deepseek | falha | falha | FP | FP | falha | falha |
| gemini1 | FP | FP | FP | FP | falha | falha |
| gemini2 | FP | FP | FP | FP | FP | revisar |
| gpt | falha | falha | falha | falha | falha | falha |

**Contagem de vereditos por modelo (os três níveis)**

| Modelo | Funcional de primeira | Falha | Revisar |
|---|---|---|---|
| claude | 4 | 2 | 0 |
| deepseek | 2 | 4 | 0 |
| gemini1 | 4 | 2 | 0 |
| gemini2 | 5 | 0 | 1 |
| gpt | 0 | 6 | 0 |
| **Total** | **15** | **14** | **1** |

Por nível: básico 6 FP / 4 falhas; intermediário 8 FP / 2 falhas; avançado 1 FP / 8 falhas / 1 revisar.

**Distribuição dos tipos de erro (30 scripts)**

| Tipo | Quantidade | Scripts |
|---|---|---|
| nenhum | 15 | claude-1 a 4, deepseek-3 e 4, gemini1-1 a 4, gemini2-1 a 5 |
| erro de lógica | 6 | deepseek-2, claude-5, claude-6, deepseek-6, gemini1-5, gemini1-6 |
| erro de alucinação | 6 | gpt-1 a gpt-6 (`ModuleNotFoundError: mininet.wifi`) |
| erro de sintaxe ou de execução | 2 | deepseek-1, deepseek-5 (`AttributeError ... 'coord'` em `net.mobility` sem position, depois de build) |
| revisar | 1 | gemini2-6 |
| resposta sem código | 0 | – |
