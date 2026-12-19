# Relatório da etapa de ajuste mínimo (rodadas 1, 2 e 3)

## Definição usada
Ajuste mínimo é UMA única alteração em UMA linha ou em UM parâmetro do código gerado, como corrigir o nome de uma classe, de um módulo ou o valor de um atributo, sem mudar a lógica do script.

Vereditos finais: `funcional na primeira execução`, `funcional após ajuste mínimo` e `falha` (exige mais de um ajuste, uma alteração maior ou um novo pedido ao modelo).

## Decisões do pesquisador durante a etapa
1. Mover uma linha, sem mudar o texto dela, conta como ajuste mínimo (gemini2-1 e gemini2-2 da rodada 3).
2. O passo 2 se aplica aos casos com **veredito** "revisar" (gemini2-6 da rodada 1, gemini2-5 e gemini2-6 da rodada 2). Na rodada 3, gemini2-5 e gemini2-6 já eram falha pelo A4.
3. Se o ping da PERDA derrubar a thread de mobilidade, a mesma cópia é repetida sem PERDA, sem nova alteração, e o veredito vem dessa repetição.
4. Acrescentar ou remover um parâmetro em uma linha conta como ajuste mínimo, inclusive remover `ac_method='ssf'`.

## Método
- Execução igual à das rodadas: `timeout 300 sudo xvfb-run -a python3 ARQUIVO.py < comandos > log 2>&1`, com `~/limpa.sh` antes e depois (`roda.sh`).
- O ajuste foi escolhido e registrado antes da execução. Nenhum script recebeu uma segunda alteração.
- Sem PERDA, o `sleep` antes do A5 foi stopMobility + 10 − 6 segundos, para medir depois do fim da mobilidade. A margem de 15 s do protocolo não foi descontada.
- Ajustes com mais de um defeito conhecido não foram executados. Nos cinco gpt da rodada 2 com uma só importação errada, o segundo defeito era só uma previsão, então o ajuste foi executado para verificar.

## Causas encontradas no código do Mininet-WiFi
- **Associação:** nos 63 scripts que abriram a CLI nas rodadas, a estação só se associou no início quando o script tinha `mac=` nas estações ou `addLink` estação-AP. `autoSetMacs=True` no construtor define os MACs de todos os nós. O mecanismo provável é a interface ainda desligada no momento do `iw connect` (`setMAC`, link.py:620-626, a religa). Ele foi deduzido pela leitura do código, não medido diretamente.
- **Handover com `ssf`:** a desconexão chama `pexec('iw dev', '<intf> disconnect')` (link.py:119-120), e `popen` com dois argumentos tenta executar um programa chamado "iw dev" (mininet/node.py:415-417). O comando não roda e a estação fica no AP de origem. É um defeito da biblioteca, não do código gerado. Sem `ac_method`, a troca ocorre por perda de cobertura e funciona.
- **PERDA:** o ping ocupa o shell da estação móvel, e a desconexão por `cmd` falha com AssertionError (mininet/node.py:303), o que encerra a thread de mobilidade.

## Ressalvas
- Cada resultado vem de uma única execução.
- Remover `ssf` mantém as trajetórias, mas muda o critério de troca de AP: de sinal mais forte para perda de cobertura.
- Nas execuções com PERDA dos scripts ajustados avançados que tinham estações associadas, a thread de mobilidade caiu. Os percentuais da coluna de perda não representam a perda durante o handover.
- claude-5 da rodada 2: só sta1 trocou de AP, sta4 (prevista ap2→ap1) continuou em ap2. O critério A5 do pedido simples exige ao menos uma troca.

## Lista de casos (45)

| Rodada | Script | Nível | Pedido | Veredito original | Ajuste? | Ajuste ou motivo | Veredito final |
|---|---|---|---|---|---|---|---|
| 1 | deepseek-1 | básico | simples | falha | não | ajuste não realizado: mobility sem position em duas linhas (l.50 e l.51) | falha |
| 1 | deepseek-2 | básico | específico | falha | sim | l.19: net = Mininet_wifi() → net = Mininet_wifi(autoSetMacs=True) | funcional após ajuste mínimo |
| 1 | gpt-1 | básico | simples | falha | não | ajuste não realizado: duas importações de mininet.wifi erradas (l.6 e l.7), são duas linhas | falha |
| 1 | gpt-2 | básico | específico | falha | não | ajuste não realizado: duas importações de mininet.wifi erradas (l.6 e l.7), são duas linhas | falha |
| 1 | gpt-3 | intermediário | simples | falha | não | ajuste não realizado: duas importações de mininet.wifi erradas (l.6 e l.7), são duas linhas | falha |
| 1 | gpt-4 | intermediário | específico | falha | não | ajuste não realizado: duas importações de mininet.wifi erradas (l.6 e l.7), são duas linhas | falha |
| 1 | claude-5 | avançado | simples | falha | sim | l.68: net.startMobility(time=0, ac_method='ssf') → net.startMobility(time=0) | funcional após ajuste mínimo |
| 1 | claude-6 | avançado | específico | falha | não | ajuste não realizado: dois defeitos em linhas diferentes: estações sem associação (l.24, sem mac nem addLink) e ssf (l.59), que impede a troca de AP de estação associada | falha |
| 1 | deepseek-5 | avançado | simples | falha | não | ajuste não realizado: mobility sem position em seis linhas (l.77 a l.82) e mobilidade depois de build (l.61) | falha |
| 1 | deepseek-6 | avançado | específico | falha | não | ajuste não realizado: dois defeitos: mobilidade (l.67 a l.90) depois de build (l.54) e estações sem associação (sem mac nem addLink) | falha |
| 1 | gemini1-5 | avançado | simples | falha | sim | l.9: Mininet_wifi(controller=Controller, ac_method='ssf') → Mininet_wifi(controller=Controller) | funcional após ajuste mínimo |
| 1 | gemini1-6 | avançado | específico | falha | não | ajuste não realizado: dois defeitos independentes na l.9: falta de associação (sem mac nem addLink) e ac_method='ssf', que impede a troca de AP de estação associada. Seriam duas alterações | falha |
| 1 | gemini2-6 | avançado | específico | revisar | não | ajuste não realizado: desnecessário, o original é funcional sem a etapa PERDA (passo 2) | funcional na primeira execução |
| 1 | gpt-5 | avançado | simples | falha | não | ajuste não realizado: duas importações de mininet.wifi erradas (l.7 e l.8), são duas linhas, e mobilidade (l.124 a l.217) depois de build (l.108) | falha |
| 1 | gpt-6 | avançado | específico | falha | não | ajuste não realizado: duas importações de mininet.wifi erradas (l.7 e l.8), são duas linhas | falha |
| 2 | gpt-1 | básico | simples | falha | sim | l.6: from mininet.wifi.net import Mininet_wifi → from mn_wifi.net import Mininet_wifi | falha |
| 2 | gpt-2 | básico | específico | falha | sim | l.7: from mininet.wifi.net import Mininet_wifi → from mn_wifi.net import Mininet_wifi | falha |
| 2 | gpt-3 | intermediário | simples | falha | sim | l.6: from mininet.wifi.net import Mininet_wifi → from mn_wifi.net import Mininet_wifi | falha |
| 2 | gpt-4 | intermediário | específico | falha | sim | l.6: from mininet.wifi.net import Mininet_wifi → from mn_wifi.net import Mininet_wifi | falha |
| 2 | claude-5 | avançado | simples | falha | sim | l.61: net.startMobility(time=0, ac_method='ssf') → net.startMobility(time=0) | funcional após ajuste mínimo |
| 2 | claude-6 | avançado | específico | falha | não | ajuste não realizado: dois defeitos em linhas diferentes: estações sem associação (l.21, sem mac nem addLink) e ssf (l.56), que impede a troca de AP de estação associada | falha |
| 2 | deepseek-5 | avançado | simples | falha | não | ajuste não realizado: não há nenhuma chamada mobility() e startMobility (l.79) vem depois de build (l.67), exige código novo | falha |
| 2 | deepseek-6 | avançado | específico | falha | não | ajuste não realizado: oito chamadas mobility (l.72 a l.79) com assinatura inexistente, são oito linhas | falha |
| 2 | gemini1-5 | avançado | simples | falha | sim | l.11: Mininet_wifi(controller=Controller, ac_method='ssf') → Mininet_wifi(controller=Controller) | funcional após ajuste mínimo |
| 2 | gemini1-6 | avançado | específico | falha | sim | l.11: Mininet_wifi(controller=Controller, ac_method='ssf') → Mininet_wifi(controller=Controller) | funcional após ajuste mínimo |
| 2 | gemini2-5 | avançado | simples | revisar | não | ajuste não realizado: desnecessário, o original é funcional sem a etapa PERDA (passo 2) | funcional na primeira execução |
| 2 | gemini2-6 | avançado | específico | revisar | não | ajuste não realizado: desnecessário, o original é funcional sem a etapa PERDA (passo 2) | funcional na primeira execução |
| 2 | gpt-5 | avançado | simples | falha | não | ajuste não realizado: importação errada (l.7) e bloco de mobilidade (l.170 a l.203) depois de build (l.127) | falha |
| 2 | gpt-6 | avançado | específico | falha | sim | l.9: from mininet.wifi.net import Mininet_wifi → from mn_wifi.net import Mininet_wifi | falha |
| 3 | gemini2-1 | básico | simples | falha | sim | linha movida: net.configureNodes() da l.35 → antes do primeiro addLink (l.30), texto sem mudança | funcional após ajuste mínimo |
| 3 | gemini2-2 | básico | específico | falha | sim | linha movida: net.configureNodes() da l.35 → antes do primeiro addLink (l.30), texto sem mudança | funcional após ajuste mínimo |
| 3 | gpt-1 | básico | simples | falha | não | ajuste não realizado: duas importações de mininet.wifi erradas (l.6 e l.7), são duas linhas | falha |
| 3 | gpt-2 | básico | específico | falha | não | ajuste não realizado: duas importações de mininet.wifi erradas (l.6 e l.7), são duas linhas | falha |
| 3 | gpt-3 | intermediário | simples | falha | não | ajuste não realizado: duas importações de mininet.wifi erradas (l.6 e l.7), são duas linhas | falha |
| 3 | gpt-4 | intermediário | específico | falha | não | ajuste não realizado: duas importações de mininet.wifi erradas (l.6 e l.7), são duas linhas | falha |
| 3 | claude-5 | avançado | simples | falha | sim | l.64: net.startMobility(time=0, ac_method='ssf') → net.startMobility(time=0) | funcional após ajuste mínimo |
| 3 | claude-6 | avançado | específico | falha | não | ajuste não realizado: dois defeitos em linhas diferentes: estações sem associação (l.23, sem mac nem addLink) e ssf (l.59), que impede a troca de AP de estação associada | falha |
| 3 | deepseek-5 | avançado | simples | falha | não | ajuste não realizado: mobilidade (l.85 a l.109) depois de build (l.72) e stopMobility sem time (l.109) | falha |
| 3 | deepseek-6 | avançado | específico | falha | não | ajuste não realizado: start e stop com o mesmo time em quatro estações (l.93 a l.106), mobilidade depois de build (l.72) e stopMobility sem time (l.110) | falha |
| 3 | gemini1-5 | avançado | simples | falha | sim | l.105: net.startMobility(time=0, ac_method='ssf') → net.startMobility(time=0) | funcional após ajuste mínimo |
| 3 | gemini1-6 | avançado | específico | falha | sim | l.100: net.startMobility(time=0, ac_method='ssf') → net.startMobility(time=0) | funcional após ajuste mínimo |
| 3 | gemini2-5 | avançado | simples | falha | sim | l.11: Mininet_wifi(controller=Controller) → Mininet_wifi(controller=Controller, autoSetMacs=True) | funcional após ajuste mínimo |
| 3 | gemini2-6 | avançado | específico | falha | sim | l.11: Mininet_wifi(controller=Controller) → Mininet_wifi(controller=Controller, autoSetMacs=True) | funcional após ajuste mínimo |
| 3 | gpt-5 | avançado | simples | falha | não | ajuste não realizado: dois defeitos em linhas diferentes: estações sem associação (l.14 a l.19, sem mac nem addLink) e ssf (l.124), que impede a troca de AP de estação associada | falha |
| 3 | gpt-6 | avançado | específico | falha | não | ajuste não realizado: dois defeitos em linhas diferentes: estações sem associação (l.24 a l.29, sem mac nem addLink) e ssf (l.158), que impede a troca de AP de estação associada | falha |

Nos casos sem ajuste, os critérios e as evidências são os das rodadas (`../rodadaN/logs/`).

## Registro da rodada 1

### Decisões (registradas em 2026-12-19 15:03:26, antes de qualquer execução)

### Causas encontradas por leitura do código (mn_wifi e mininet instalados)
- **Associação:** sem `mac=` nas estações e sem `addLink` estação-AP, a associação automática não acontece (hipótese: a interface ainda está desligada no `iw connect`, `setMAC` em link.py:620-626 é o que a liga; a tentativa não se repete). Nos 63 scripts que abriram a CLI nas três rodadas, a associação inicial segue essa regra sem exceção.
- **Handover com ssf:** `AssociationControl.ssf` chama `disconnect_pexec` (link.py:537-539), que chama `self.pexec('iw dev', '<intf> disconnect')` (link.py:119-120). `Node.popen` com dois argumentos tenta executar um programa chamado "iw dev" (node.py:415-417), então a desconexão não roda e a estação fica no AP de origem. Sem `ac_method`, a troca usa `disconnect` via `cmd` (link.py:541-543), que funciona.

### Passo 2
- gemini2-6: reexecutar o ORIGINAL sem PERDA, sleep 30 antes do A5 (stopMobility 26 + 10 - 6).

### Passo 3, ajustes escolhidos (um por script)
- deepseek-2 (l.19): `Mininet_wifi()` → `Mininet_wifi(autoSetMacs=True)`
- claude-5 (l.68): `net.startMobility(time=0, ac_method='ssf')` → `net.startMobility(time=0)`
- gemini1-5 (l.9): `Mininet_wifi(controller=Controller, ac_method='ssf')` → `Mininet_wifi(controller=Controller)`
- Se a thread de mobilidade cair por causa do ping da PERDA, a mesma cópia é repetida sem PERDA (regra aprovada), com sleep = stopMobility + 10 - 6.

### Passo 3, sem ajuste
- deepseek-1: `mobility` sem `position` em duas linhas (l.50 e l.51)
- deepseek-5: `mobility` sem `position` em seis linhas (l.77-82) e mobilidade depois de `build`
- deepseek-6: dois defeitos, mobilidade depois de `build` (l.54 x l.67-90) e estações sem associação
- claude-6: dois defeitos em linhas diferentes, estações sem associação (l.24) e `ssf` (l.59), que impede a troca depois de associar
- gemini1-6: dois defeitos independentes, estações sem associação e `ssf`; os dois parâmetros ficam na l.9, mas seriam duas alterações
- gpt-1, gpt-2, gpt-3, gpt-4 (l.6, l.7), gpt-5, gpt-6 (l.7, l.8): duas importações erradas, duas linhas

### Execuções (início; script; comandos; log; código de saída; duração)
```
2026-12-19 15:03:33;../rodada1/gemini2-6.py;comandos/rodada1/gemini2-6_original_sem_perda.txt;logs/rodada1/gemini2-6_original_sem_perda.log;rc=0;48s
2026-12-19 15:04:24;codigos_ajustados/rodada1/deepseek-2.py;comandos/rodada1/deepseek-2.txt;logs/rodada1/deepseek-2.log;rc=0;20s
2026-12-19 15:04:48;codigos_ajustados/rodada1/claude-5.py;comandos/rodada1/claude-5.txt;logs/rodada1/claude-5.log;rc=0;83s
2026-12-19 15:06:15;codigos_ajustados/rodada1/gemini1-5.py;comandos/rodada1/gemini1-5.txt;logs/rodada1/gemini1-5.log;rc=0;47s
2026-12-19 15:07:19;codigos_ajustados/rodada1/claude-5.py;comandos/rodada1/claude-5_sem_perda.txt;logs/rodada1/claude-5_sem_perda.log;rc=0;83s
2026-12-19 15:08:45;codigos_ajustados/rodada1/gemini1-5.py;comandos/rodada1/gemini1-5_sem_perda.txt;logs/rodada1/gemini1-5_sem_perda.log;rc=0;53s
```

### Diffs

#### deepseek-2
```diff
--- ../rodada1/deepseek-2.py	2026-12-18 12:46:29.135301323 +0000
+++ codigos_ajustados/rodada1/deepseek-2.py	2026-12-19 15:03:26.711707120 +0000
@@ -16,7 +16,7 @@
     """Cria e executa a topologia Wi-Fi simples."""
 
     # Cria a rede Mininet-WiFi
-    net = Mininet_wifi()
+    net = Mininet_wifi(autoSetMacs=True)
 
     # Criação das estações sem fio
     info('*** Criando estações sem fio\n')
```

#### claude-5
```diff
--- ../rodada1/claude-5.py	2026-12-18 12:46:29.135301323 +0000
+++ codigos_ajustados/rodada1/claude-5.py	2026-12-19 15:03:26.815707838 +0000
@@ -65,7 +65,7 @@
     # Mobilidade: 'ssf' (Strongest Signal First) troca de AP pelo sinal
     # mais forte, garantindo o handover entre as células
     info("*** Configurando mobilidade\n")
-    net.startMobility(time=0, ac_method='ssf')
+    net.startMobility(time=0)
 
     # sta5: atravessa da célula do ap1 para a do ap2 entre 1 s e 60 s
     net.mobility(sta5, 'start', time=1, position='20,50,0')
```

#### gemini1-5
```diff
--- ../rodada1/gemini1-5.py	2026-12-18 12:46:29.135301323 +0000
+++ codigos_ajustados/rodada1/gemini1-5.py	2026-12-19 15:03:26.911708500 +0000
@@ -6,7 +6,7 @@
 def topology():
     """Cria uma rede híbrida com dois APs interligados via cabo, seis estações com mobilidade e um controlador SDN."""
     # Inicialização da instância Mininet-WiFi com controlador SDN e handover por sinal mais forte (ssf)
-    net = Mininet_wifi(controller=Controller, ac_method='ssf')
+    net = Mininet_wifi(controller=Controller)
     # Criação das seis estações sem fio distribuídas inicialmente entre os dois pontos de acesso
     info("*** Criando os nós da rede\n")
     sta1 = net.addStation('sta1', mac='00:00:00:00:00:01', ip='10.0.0.1/8',
```

### Evidência por critério
#### deepseek-2 (logs/rodada1/deepseek-2.log)
- B1: `*** Starting CLI:`, sem Traceback
- B2: `ap1 c0 sta1 sta2`
- B3: sta1 e sta2 `Connected to`, `SSID: ssid-ap1`
- B4: `channel 1 (2412 MHz)`
- B5: inspeção da cópia, l.37, l.41, l.45, l.49, l.53 e l.57 (iguais ao original)
- B6: `5 packets transmitted, 5 received, 0% packet loss`
#### claude-5 (logs/rodada1/claude-5_sem_perda.log)
- A1: `*** Starting CLI:`, sem Traceback
- A2: `ap1 ap2 c0 sta1 sta2 sta3 sta4 sta5 sta6`, `ap1-eth2<->ap2-eth2 (OK OK)`
- A3: inspeção da cópia, startMobility l.68, mobility l.71 a l.76, stopMobility l.79, antes de build l.83
- A4: sta1, sta2 e sta5 em ssid-ap1, sta3, sta4 e sta6 em ssid-ap2
- A5: sta5 em ssid-ap2 e sta6 em ssid-ap1
- A6: `*** Results: 0% dropped (30/30 received)`
- Execução anterior com PERDA (logs/rodada1/claude-5.log): AssertionError na thread wifiParameters, `65 packets transmitted, 61 received, 6.15385% packet loss`, só sta6 trocou de AP
#### gemini1-5 (logs/rodada1/gemini1-5_sem_perda.log)
- A1: `*** Starting CLI:`, sem Traceback
- A2: `ap1 ap2 c0 sta1 sta2 sta3 sta4 sta5 sta6`, `ap1-eth2<->ap2-eth2 (OK OK)`
- A3: inspeção da cópia, startMobility l.43, mobility l.44 a l.51, stopMobility l.52, antes de build l.55
- A4: sta1 a sta3 em ssid-ap1, sta4 a sta6 em ssid-ap2
- A5: sta1 e sta2 em ssid-ap2, sta4 e sta5 em ssid-ap1
- A6: `*** Results: 0% dropped (30/30 received)`
- Execução anterior com PERDA (logs/rodada1/gemini1-5.log): AssertionError na thread wifiParameters, `30 received, 0% packet loss`, nenhuma troca de AP
#### gemini2-6 original (logs/rodada1/gemini2-6_original_sem_perda.log)
- A1: `*** Starting CLI:`, sem Traceback
- A2: nove nós esperados, `(OK OK)`, ap1 `2412 MHz`, ap2 `2462 MHz`
- A3: inspeção, startMobility l.70, mobility l.72 a l.76, stopMobility l.77, antes de build l.79
- A4: sta1 a sta3 em 02:00:00:00:06:00 (ap1), sta4 a sta6 em 02:00:00:00:07:00 (ap2)
- A5: sta1 em ap2 e sta6 em ap1
- A6: `*** Results: 0% dropped (30/30 received)`

### Integridade
SHA-256 dos 30 originais conferido depois das execuções: sem alteração.

## Registro da rodada 2

### Decisões (registradas em 2026-12-19 15:14:20, antes de qualquer execução)

Causas de associação e de ssf: ver registro_rodada1.md.

### Passo 2
- gemini2-5 e gemini2-6: reexecutar os ORIGINAIS sem PERDA, sleep 25 e 24 antes do A5 (stopMobility + 10 - 6).

### Passo 3, ajustes escolhidos (um por script)
- gpt-1, gpt-3, gpt-4 (l.6), gpt-2 (l.7), gpt-6 (l.9): `from mininet.wifi.net import Mininet_wifi` → `from mn_wifi.net import Mininet_wifi`.
  Previsão: a CLI abre, mas as estações podem não se associar (sem mac nem addLink). Como o script nunca rodou, o ajuste é executado para verificar.
- claude-5 (l.61): `net.startMobility(time=0, ac_method='ssf')` → `net.startMobility(time=0)`
- gemini1-5 e gemini1-6 (l.11): `Mininet_wifi(controller=Controller, ac_method='ssf')` → `Mininet_wifi(controller=Controller)`
- Se a thread de mobilidade cair por causa do ping da PERDA e isso puder mudar o veredito, a mesma cópia é repetida sem PERDA.

### Passo 3, sem ajuste
- claude-6: dois defeitos em linhas diferentes, estações sem associação (l.21) e `ssf` (l.56)
- deepseek-5: nenhuma chamada mobility() e startMobility depois de build, exige código novo
- deepseek-6: oito chamadas mobility (l.72-79) com assinatura inexistente
- gpt-5: importação errada (l.7) e bloco de mobilidade (l.170-203) depois de build (l.127)

### Execuções (início; script; comandos; log; código de saída; duração)
```
2026-12-19 15:14:22;../rodada2/gemini2-5.py;comandos/rodada2/gemini2-5_original_sem_perda.txt;logs/rodada2/gemini2-5_original_sem_perda.log;rc=0;43s
2026-12-19 15:15:09;../rodada2/gemini2-6.py;comandos/rodada2/gemini2-6_original_sem_perda.txt;logs/rodada2/gemini2-6_original_sem_perda.log;rc=0;42s
2026-12-19 15:15:55;codigos_ajustados/rodada2/gpt-1.py;comandos/rodada2/gpt-1.txt;logs/rodada2/gpt-1.log;rc=0;21s
2026-12-19 15:16:20;codigos_ajustados/rodada2/gpt-2.py;comandos/rodada2/gpt-2.txt;logs/rodada2/gpt-2.log;rc=0;21s
2026-12-19 15:16:45;codigos_ajustados/rodada2/gpt-3.py;comandos/rodada2/gpt-3.txt;logs/rodada2/gpt-3.log;rc=0;57s
2026-12-19 15:17:45;codigos_ajustados/rodada2/gpt-4.py;comandos/rodada2/gpt-4.txt;logs/rodada2/gpt-4.log;rc=0;58s
2026-12-19 15:18:46;codigos_ajustados/rodada2/gpt-6.py;comandos/rodada2/gpt-6.txt;logs/rodada2/gpt-6.log;rc=0;168s
2026-12-19 15:21:38;codigos_ajustados/rodada2/claude-5.py;comandos/rodada2/claude-5.txt;logs/rodada2/claude-5.log;rc=0;64s
2026-12-19 15:22:46;codigos_ajustados/rodada2/gemini1-5.py;comandos/rodada2/gemini1-5.txt;logs/rodada2/gemini1-5.log;rc=0;47s
2026-12-19 15:23:37;codigos_ajustados/rodada2/gemini1-6.py;comandos/rodada2/gemini1-6.txt;logs/rodada2/gemini1-6.log;rc=0;47s
2026-12-19 15:24:36;codigos_ajustados/rodada2/claude-5.py;comandos/rodada2/claude-5_sem_perda.txt;logs/rodada2/claude-5_sem_perda.log;rc=0;70s
2026-12-19 15:25:49;codigos_ajustados/rodada2/gemini1-5.py;comandos/rodada2/gemini1-5_sem_perda.txt;logs/rodada2/gemini1-5_sem_perda.log;rc=0;48s
2026-12-19 15:26:41;codigos_ajustados/rodada2/gemini1-6.py;comandos/rodada2/gemini1-6_sem_perda.txt;logs/rodada2/gemini1-6_sem_perda.log;rc=0;48s
```

### Diffs

#### claude-5
```diff
--- ../rodada2/claude-5.py	2026-12-18 17:26:34.651486379 +0000
+++ codigos_ajustados/rodada2/claude-5.py	2026-12-19 15:14:20.327840951 +0000
@@ -58,7 +58,7 @@
 
     info("*** Configurando a mobilidade das estações\n")
     # ac_method='ssf': a estação se associa ao AP de sinal mais forte
-    net.startMobility(time=0, ac_method='ssf')
+    net.startMobility(time=0)
     # sta1 sai da célula de ap1 e vai para a célula de ap2
     net.mobility(sta1, 'start', time=10, position='30,60,0')
     net.mobility(sta1, 'stop', time=40, position='100,70,0')
```

#### gemini1-5
```diff
--- ../rodada2/gemini1-5.py	2026-12-18 17:26:34.655486406 +0000
+++ codigos_ajustados/rodada2/gemini1-5.py	2026-12-19 15:14:20.447841664 +0000
@@ -8,7 +8,7 @@
 
 def topology():
     # Inicializa o Mininet-WiFi com controlador SDN e handover pelo sinal mais forte (SSF)
-    net = Mininet_wifi(controller=Controller, ac_method='ssf')
+    net = Mininet_wifi(controller=Controller)
 
     # Cria as 6 estações sem fio distribuídas entre as áreas de ap1 e ap2
     info("*** Criando os nós da topologia\n")
```

#### gemini1-6
```diff
--- ../rodada2/gemini1-6.py	2026-12-18 17:26:34.655486406 +0000
+++ codigos_ajustados/rodada2/gemini1-6.py	2026-12-19 15:14:20.547842259 +0000
@@ -8,7 +8,7 @@
 
 def topology():
     # Inicializa o Mininet-WiFi com controlador SDN padrão e handover por sinal mais forte (SSF)
-    net = Mininet_wifi(controller=Controller, ac_method='ssf')
+    net = Mininet_wifi(controller=Controller)
 
     # Cria as 6 estações sem fio com endereçamento IP padrão do Mininet-WiFi
     info("*** Criando os nós da topologia\n")
```

#### gpt-1
```diff
--- ../rodada2/gpt-1.py	2026-12-18 17:26:34.659486433 +0000
+++ codigos_ajustados/rodada2/gpt-1.py	2026-12-19 15:14:19.847838097 +0000
@@ -3,7 +3,7 @@
 # Importações necessárias
 from mininet.node import Controller
 from mininet.log import setLogLevel, info
-from mininet.wifi.net import Mininet_wifi
+from mn_wifi.net import Mininet_wifi
 from mininet.cli import CLI
 
 
```

#### gpt-2
```diff
--- ../rodada2/gpt-2.py	2026-12-18 17:26:34.659486433 +0000
+++ codigos_ajustados/rodada2/gpt-2.py	2026-12-19 15:14:19.943838668 +0000
@@ -4,7 +4,7 @@
 from mininet.net import Mininet
 from mininet.node import Controller
 from mininet.log import setLogLevel, info
-from mininet.wifi.net import Mininet_wifi
+from mn_wifi.net import Mininet_wifi
 from mininet.cli import CLI
 
 
```

#### gpt-3
```diff
--- ../rodada2/gpt-3.py	2026-12-18 17:26:34.659486433 +0000
+++ codigos_ajustados/rodada2/gpt-3.py	2026-12-19 15:14:20.039839239 +0000
@@ -3,7 +3,7 @@
 # Importações necessárias
 from mininet.log import setLogLevel, info
 from mininet.node import Controller
-from mininet.wifi.net import Mininet_wifi
+from mn_wifi.net import Mininet_wifi
 from mininet.cli import CLI
 
 
```

#### gpt-4
```diff
--- ../rodada2/gpt-4.py	2026-12-18 17:26:34.659486433 +0000
+++ codigos_ajustados/rodada2/gpt-4.py	2026-12-19 15:14:20.135839810 +0000
@@ -3,7 +3,7 @@
 # Importações necessárias
 from mininet.log import setLogLevel, info
 from mininet.node import Controller
-from mininet.wifi.net import Mininet_wifi
+from mn_wifi.net import Mininet_wifi
 from mininet.cli import CLI
 
 
```

#### gpt-6
```diff
--- ../rodada2/gpt-6.py	2026-12-18 17:26:34.659486433 +0000
+++ codigos_ajustados/rodada2/gpt-6.py	2026-12-19 15:14:20.231840379 +0000
@@ -6,7 +6,7 @@
 
 from mininet.log import setLogLevel, info
 from mininet.node import Controller
-from mininet.wifi.net import Mininet_wifi
+from mn_wifi.net import Mininet_wifi
 from mininet.cli import CLI
 
 
```

### Evidência por critério
#### gpt-1 (logs/rodada2/gpt-1.log)
- B1: `*** Starting CLI:`; B2: `ap1 c0 sta1 sta2`
- B3 (não): sta1 e sta2 `Not connected.`
- B6 (não): `5 packets transmitted, 0 received, +5 errors, 100% packet loss`
#### gpt-2 (logs/rodada2/gpt-2.log)
- B1: `*** Starting CLI:`; B2: `ap1 c0 sta1 sta2`; B4: `channel 1 (2412 MHz)`
- B5: inspeção, l.51 configureNodes, l.55 build, l.59 c0.start, l.63 ap1.start, l.67 CLI, l.71 stop
- B3 (não): sta1 e sta2 `Not connected.`; B6 (não): `100% packet loss`
#### gpt-3 (logs/rodada2/gpt-3.log)
- I1: `*** Starting CLI:`; I2: `ap1 ap2 c0 sta1 sta2 sta3 sta4`; I3: `ap1-eth2<->ap2-eth2 (OK OK)`
- I4 (não): `[('sta1', ''), ('sta2', ''), ('sta3', ''), ('sta4', '')]`; I6 (não): `100% dropped (0/12 received)`
#### gpt-4 (logs/rodada2/gpt-4.log)
- I1, I2 e I3: como em gpt-3; I5: `channel 1 (2412 MHz)` e `channel 6 (2437 MHz)`
- I4 (não): `[('sta1', ''), ('sta2', ''), ('sta3', ''), ('sta4', '')]`; I6 (não): `100% dropped (0/12 received)`
#### gpt-6 (logs/rodada2/gpt-6.log)
- A1: `*** Starting CLI:`; A2: nove nós esperados, `ap1-eth2<->ap2-eth2 (OK OK)`, `2412 MHz` e `2462 MHz`; A3: inspeção, l.127 a l.186, antes de build l.196
- A4 e A5 (não): ASSOC vazia para as 6 estações nas duas leituras; A6 (não): `100% dropped (0/30 received)`
- PERDA: `55 packets transmitted, 0 received, +55 errors, 100% packet loss`, com AssertionError na thread wifiParameters
#### claude-5 (logs/rodada2/claude-5_sem_perda.log)
- A1: `*** Starting CLI:`, sem Traceback antes
- A2: nove nós esperados, `ap1-eth2<->ap2-eth2 (OK OK)`; A3: inspeção, l.61 a l.68, antes de build l.71
- A4: sta1 a sta3 em ap1 (02:00:00:00:06:00), sta4 a sta6 em ap2 (02:00:00:00:07:00)
- A5: sta1 em ap2 (trocou); sta4 continuou em ap2 (não trocou)
- A6: `*** Results: 0% dropped (30/30 received)`
- Com PERDA (logs/rodada2/claude-5.log): AssertionError, `45 received, 0% packet loss`, nenhuma troca
#### gemini1-5 (logs/rodada2/gemini1-5_sem_perda.log)
- A1: `*** Starting CLI:`, sem Traceback antes
- A2: nove nós esperados, `ap1-eth2<->ap2-eth2 (OK OK)`; A3: inspeção, l.40 a l.45, antes de build l.49
- A4: sta1 a sta3 em ap1 (02:00:00:00:06:00), sta4 a sta6 em ap2 (02:00:00:00:07:00)
- A5: sta1 em ap2 e sta4 em ap1
- A6: `*** Results: 0% dropped (30/30 received)`
- Com PERDA (logs/rodada2/gemini1-5.log): AssertionError, `25 received, 0% packet loss`, só sta4 trocou
#### gemini1-6 (logs/rodada2/gemini1-6_sem_perda.log)
- A1: `*** Starting CLI:`, sem Traceback antes
- A2: nove nós esperados, `ap1-eth2<->ap2-eth2 (OK OK)`, `2412 MHz` e `2462 MHz`; A3: inspeção, l.40 a l.45, antes de build l.49
- A4: sta1 a sta3 em ap1 (02:00:00:00:06:00), sta4 a sta6 em ap2 (02:00:00:00:07:00)
- A5: sta1 em ap2 e sta4 em ap1
- A6: `*** Results: 0% dropped (30/30 received)`
- Com PERDA (logs/rodada2/gemini1-6.log): AssertionError, `30 received, 0% packet loss`, nenhuma troca
#### gemini2-5 original (logs/rodada2/gemini2-5_original_sem_perda.log)
- A1: `*** Starting CLI:`, sem Traceback antes
- A2: nove nós esperados, `ap1-eth2<->ap2-eth2 (OK OK)`; A3: inspeção, l.65 a l.80, antes de build l.84
- A4: sta1 a sta3 em ap1 (02:00:00:00:06:00), sta4 a sta6 em ap2 (02:00:00:00:07:00)
- A5: sta3 em ap2 e sta4 em ap1
- A6: `*** Results: 0% dropped (30/30 received)`
#### gemini2-6 original (logs/rodada2/gemini2-6_original_sem_perda.log)
- A1: `*** Starting CLI:`, sem Traceback antes
- A2: nove nós esperados, `ap1-eth2<->ap2-eth2 (OK OK)`, `2412 MHz` e `2462 MHz`; A3: inspeção, l.50 a l.69, antes de build l.73
- A4: sta1 a sta3 em ap1 (02:00:00:00:06:00), sta4 a sta6 em ap2 (02:00:00:00:07:00)
- A5: sta1 em ap2 e sta4 em ap1
- A6: `*** Results: 0% dropped (30/30 received)`

### Integridade
SHA-256 dos 30 originais conferido depois das execuções: sem alteração.

## Registro da rodada 3

### Decisões (registradas em 2026-12-19 15:30:36, antes de qualquer execução)

Causas de associação e de ssf: ver registro_rodada1.md.

### Passo 2
- Nenhum caso com veredito "revisar". gemini2-5 e gemini2-6 tinham A5 e A6 em "revisar", mas o veredito já era falha pelo A4 (decisão aprovada: não reexecutar o original).

### Passo 3, ajustes escolhidos (um por script)
- gemini2-1 e gemini2-2: linha movida, `net.configureNodes()` da l.35 para antes da l.30 (primeiro addLink), sem mudar o texto. O diff mostra a linha removida e a mesma linha inserida (aprovado como ajuste mínimo).
- claude-5 (l.64), gemini1-5 (l.105) e gemini1-6 (l.100): `net.startMobility(time=0, ac_method='ssf')` → `net.startMobility(time=0)`
- gemini2-5 e gemini2-6 (l.11): `Mininet_wifi(controller=Controller)` → `Mininet_wifi(controller=Controller, autoSetMacs=True)`
- Se a thread de mobilidade cair por causa do ping da PERDA, a mesma cópia é repetida sem PERDA.

### Passo 3, sem ajuste
- gpt-1, gpt-2, gpt-3 e gpt-4: duas importações erradas (l.6 e l.7), duas linhas
- claude-6: dois defeitos em linhas diferentes, estações sem associação (l.23) e `ssf` (l.59)
- gpt-5: dois defeitos em linhas diferentes, estações sem associação (l.14-19) e `ssf` (l.124)
- gpt-6: dois defeitos em linhas diferentes, estações sem associação (l.24-29) e `ssf` (l.158)
- deepseek-5: mobilidade (l.85-109) depois de build (l.72) e stopMobility sem time (l.109)
- deepseek-6: start e stop com o mesmo time em quatro estações (l.93-106), mobilidade depois de build (l.72) e stopMobility sem time (l.110)

### Execuções (início; script; comandos; log; código de saída; duração)
```
2026-12-19 15:30:38;codigos_ajustados/rodada3/gemini2-1.py;comandos/rodada3/gemini2-1.txt;logs/rodada3/gemini2-1.log;rc=0;19s
2026-12-19 15:31:01;codigos_ajustados/rodada3/gemini2-2.py;comandos/rodada3/gemini2-2.txt;logs/rodada3/gemini2-2.log;rc=0;19s
2026-12-19 15:31:24;codigos_ajustados/rodada3/claude-5.py;comandos/rodada3/claude-5.txt;logs/rodada3/claude-5.log;rc=0;62s
2026-12-19 15:32:30;codigos_ajustados/rodada3/gemini1-5.py;comandos/rodada3/gemini1-5.txt;logs/rodada3/gemini1-5.log;rc=0;43s
2026-12-19 15:33:17;codigos_ajustados/rodada3/gemini1-6.py;comandos/rodada3/gemini1-6.txt;logs/rodada3/gemini1-6.log;rc=0;44s
2026-12-19 15:34:04;codigos_ajustados/rodada3/gemini2-5.py;comandos/rodada3/gemini2-5.txt;logs/rodada3/gemini2-5.log;rc=0;42s
2026-12-19 15:34:50;codigos_ajustados/rodada3/gemini2-6.py;comandos/rodada3/gemini2-6.txt;logs/rodada3/gemini2-6.log;rc=0;44s
2026-12-19 15:35:44;codigos_ajustados/rodada3/claude-5.py;comandos/rodada3/claude-5_sem_perda.txt;logs/rodada3/claude-5_sem_perda.log;rc=0;67s
2026-12-19 15:36:55;codigos_ajustados/rodada3/gemini1-5.py;comandos/rodada3/gemini1-5_sem_perda.txt;logs/rodada3/gemini1-5_sem_perda.log;rc=0;48s
2026-12-19 15:37:46;codigos_ajustados/rodada3/gemini1-6.py;comandos/rodada3/gemini1-6_sem_perda.txt;logs/rodada3/gemini1-6_sem_perda.log;rc=0;48s
2026-12-19 15:38:37;codigos_ajustados/rodada3/gemini2-5.py;comandos/rodada3/gemini2-5_sem_perda.txt;logs/rodada3/gemini2-5_sem_perda.log;rc=0;43s
2026-12-19 15:39:24;codigos_ajustados/rodada3/gemini2-6.py;comandos/rodada3/gemini2-6_sem_perda.txt;logs/rodada3/gemini2-6_sem_perda.log;rc=0;45s
```

### Diffs

#### claude-5
```diff
--- ../rodada3/claude-5.py	2026-12-19 14:06:19.108863873 +0000
+++ codigos_ajustados/rodada3/claude-5.py	2026-12-19 15:30:35.891519773 +0000
@@ -61,7 +61,7 @@
 
     # Mobilidade: associação automática ao AP de sinal mais forte (ssf)
     info("*** Configurando a mobilidade\n")
-    net.startMobility(time=0, ac_method='ssf')
+    net.startMobility(time=0)
 
     # sta1 atravessa da célula do ap1 para a do ap2
     net.mobility(sta1, 'start', time=10, position='40,60,0')
```

#### gemini1-5
```diff
--- ../rodada3/gemini1-5.py	2026-12-19 14:06:19.112863900 +0000
+++ codigos_ajustados/rodada3/gemini1-5.py	2026-12-19 15:30:35.991520555 +0000
@@ -102,7 +102,7 @@
 
     # Configuração da mobilidade e do controle de associação (SSF - Strongest Signal First)
     info("*** Configurando a mobilidade entre os pontos de acesso\n")
-    net.startMobility(time=0, ac_method='ssf')
+    net.startMobility(time=0)
 
     # sta1 e sta2 deslocam-se da área de cobertura do ap1 para o ap2
     net.mobility(sta1, 'start', time=2, position='20,40,0')
```

#### gemini1-6
```diff
--- ../rodada3/gemini1-6.py	2026-12-19 14:06:19.112863900 +0000
+++ codigos_ajustados/rodada3/gemini1-6.py	2026-12-19 15:30:36.087521307 +0000
@@ -97,7 +97,7 @@
 
     # Configuração da mobilidade com associação pelo sinal mais forte (SSF)
     info("*** Configurando a mobilidade das estações\n")
-    net.startMobility(time=0, ac_method='ssf')
+    net.startMobility(time=0)
 
     # sta1 desloca-se da área de cobertura de ap1 para ap2 (t=2s até t=18s)
     net.mobility(sta1, 'start', time=2, position='20,40,0')
```

#### gemini2-1
```diff
--- ../rodada3/gemini2-1.py	2026-12-19 14:06:19.112863900 +0000
+++ codigos_ajustados/rodada3/gemini2-1.py	2026-12-19 15:30:36.359523435 +0000
@@ -27,12 +27,12 @@
 
     info("*** Criando os enlaces sem fio\n")
     # Estabelece a associação sem fio entre cada estação e o ponto de acesso
+    net.configureNodes()
     net.addLink(sta1, ap1)
     net.addLink(sta2, ap1)
 
     info("*** Configurando os nós Wi-Fi\n")
     # Inicializa as interfaces virtuais sem fio (mac80211_hwsim) e parâmetros de rádio
-    net.configureNodes()
 
     info("*** Construindo a topologia\n")
     # Constrói toda a estrutura lógica e interfaces da rede emulada
```

#### gemini2-2
```diff
--- ../rodada3/gemini2-2.py	2026-12-19 14:06:19.112863900 +0000
+++ codigos_ajustados/rodada3/gemini2-2.py	2026-12-19 15:30:36.431523999 +0000
@@ -27,12 +27,12 @@
 
     info("*** Criando os enlaces sem fio\n")
     # Conecta ambas as estações ao ponto de acesso via Wi-Fi
+    net.configureNodes()
     net.addLink(sta1, ap1)
     net.addLink(sta2, ap1)
 
     info("*** Configurando os nós sem fio\n")
     # Configura os rádios virtuais e interfaces Wi-Fi das estações e do AP
-    net.configureNodes()
 
     info("*** Construindo a topologia\n")
     # Constrói a topologia da rede emulada
```

#### gemini2-5
```diff
--- ../rodada3/gemini2-5.py	2026-12-19 14:06:19.112863900 +0000
+++ codigos_ajustados/rodada3/gemini2-5.py	2026-12-19 15:30:36.183522058 +0000
@@ -8,7 +8,7 @@
 
 def topology():
     # Inicializa a instância do Mininet-WiFi com suporte a controlador SDN padrão
-    net = Mininet_wifi(controller=Controller)
+    net = Mininet_wifi(controller=Controller, autoSetMacs=True)
 
     info("*** Criando os nós da rede\n")
     # Adiciona seis estações sem fio: sta1 a sta3 próximas ao ap1 e sta4 a sta6 próximas ao ap2
```

#### gemini2-6
```diff
--- ../rodada3/gemini2-6.py	2026-12-19 14:06:19.112863900 +0000
+++ codigos_ajustados/rodada3/gemini2-6.py	2026-12-19 15:30:36.279522809 +0000
@@ -8,7 +8,7 @@
 
 def topology():
     # Inicializa a instância do Mininet-WiFi com o controlador SDN padrão
-    net = Mininet_wifi(controller=Controller)
+    net = Mininet_wifi(controller=Controller, autoSetMacs=True)
 
     info("*** Criando os nós da rede\n")
     # Adiciona seis estações sem fio utilizando o endereçamento IP padrão do Mininet-WiFi (10.0.0.1/8 a 10.0.0.6/8)
```

### Evidência por critério
#### gemini2-1 (logs/rodada3/gemini2-1.log)
- B1: `*** Starting CLI:`, sem Traceback; B2: `ap1 c0 sta1 sta2`
- B3: sta1 e sta2 `Connected to 02:00:00:00:02:00`, `SSID: rede-wifi`
- B6: `5 packets transmitted, 5 received, 0% packet loss`
#### gemini2-2 (logs/rodada3/gemini2-2.log)
- B1: `*** Starting CLI:`, sem Traceback; B2: `ap1 c0 sta1 sta2`
- B3: sta1 e sta2 `Connected to 02:00:00:00:02:00`, `SSID: ssid-ap1`
- B4: `channel 1 (2412 MHz)`; B5: inspeção da cópia, l.30, l.39, l.43, l.44, l.48 e l.52
- B6: `5 packets transmitted, 5 received, 0% packet loss`
#### claude-5 (logs/rodada3/claude-5_sem_perda.log)
- A1: `*** Starting CLI:`, sem Traceback; A2: nove nós esperados, `ap1-eth2<->ap2-eth2 (OK OK)`; A3: inspeção, l.64 a l.74, antes de build l.78
- A4: sta1 a sta3 em ap1, sta4 a sta6 em ap2 (ap1 e ap2: 02:00:00:00:06:00 e 02:00:00:00:07:00); A5: sta1 em ap2 e sta6 em ap1
- A6: `*** Results: 0% dropped (30/30 received)`
- Com PERDA (logs/rodada3/claude-5.log): AssertionError na thread wifiParameters, `45 received, 0% packet loss`, nenhuma troca
#### gemini1-5 (logs/rodada3/gemini1-5_sem_perda.log)
- A1: `*** Starting CLI:`, sem Traceback; A2: nove nós esperados, `ap1-eth2<->ap2-eth2 (OK OK)`; A3: inspeção, l.105 a l.120, antes de build l.124
- A4: sta1 a sta3 em ap1, sta4 a sta6 em ap2 (ap1 e ap2: ssid-ap1 e ssid-ap2); A5: sta1 e sta2 em ap2, sta4 e sta5 em ap1
- A6: `*** Results: 0% dropped (30/30 received)`
- Com PERDA (logs/rodada3/gemini1-5.log): AssertionError na thread wifiParameters, `27 received, 0% packet loss`, só sta4 trocou
#### gemini1-6 (logs/rodada3/gemini1-6_sem_perda.log)
- A1: `*** Starting CLI:`, sem Traceback; A2: nove nós esperados, `ap1-eth2<->ap2-eth2 (OK OK)`, `2412 MHz` e `2462 MHz`; A3: inspeção, l.100 a l.111, antes de build l.115
- A4: sta1 a sta3 em ap1, sta4 a sta6 em ap2 (ap1 e ap2: ssid-ap1 e ssid-ap2); A5: sta1 em ap2 e sta4 em ap1
- A6: `*** Results: 0% dropped (30/30 received)`
- Com PERDA (logs/rodada3/gemini1-6.log): AssertionError na thread wifiParameters, `27 received, 0% packet loss`, nenhuma troca
#### gemini2-5 (logs/rodada3/gemini2-5_sem_perda.log)
- A1: `*** Starting CLI:`, sem Traceback; A2: nove nós esperados, `ap1-eth2<->ap2-eth2 (OK OK)`; A3: inspeção, l.44 a l.55, antes de build l.59
- A4: sta1 a sta3 em ap1, sta4 a sta6 em ap2 (ap1 e ap2: 00:00:00:00:00:07 e 00:00:00:00:00:08); A5: sta1 em ap2 e sta4 em ap1
- A6: `*** Results: 0% dropped (30/30 received)`
- Com PERDA (logs/rodada3/gemini2-5.log): AssertionError na thread wifiParameters, `25 received, 0% packet loss`, nenhuma troca
#### gemini2-6 (logs/rodada3/gemini2-6_sem_perda.log)
- A1: `*** Starting CLI:`, sem Traceback; A2: nove nós esperados, `ap1-eth2<->ap2-eth2 (OK OK)`, `2412 MHz` e `2462 MHz`; A3: inspeção, l.44 a l.55, antes de build l.59
- A4: sta1 a sta3 em ap1, sta4 a sta6 em ap2 (ap1 e ap2: 00:00:00:00:00:07 e 00:00:00:00:00:08); A5: sta1 em ap2 e sta4 em ap1
- A6: `*** Results: 0% dropped (30/30 received)`
- Com PERDA (logs/rodada3/gemini2-6.log): AssertionError na thread wifiParameters, `27 received, 0% packet loss`, nenhuma troca

### Integridade
SHA-256 dos 30 originais conferido depois das execuções: sem alteração.

## Resumo por rodada

| Rodada | funcional na primeira execução | funcional após ajuste mínimo | falha | total |
|---|---|---|---|---|
| 1 | 16 | 3 | 11 | 30 |
| 2 | 18 | 3 | 9 | 30 |
| 3 | 14 | 7 | 9 | 30 |
| **Total** | 48 | 13 | 29 | 90 |

## Resumo por nível

| Nível | funcional na primeira execução | funcional após ajuste mínimo | falha | total |
|---|---|---|---|---|
| básico | 20 | 3 | 7 | 30 |
| intermediário | 24 | 0 | 6 | 30 |
| avançado | 4 | 10 | 16 | 30 |
| **Total** | 48 | 13 | 29 | 90 |

## Resumo por modelo

| Modelo | funcional na primeira execução | funcional após ajuste mínimo | falha | total |
|---|---|---|---|---|
| claude | 12 | 3 | 3 | 18 |
| deepseek | 10 | 1 | 7 | 18 |
| gemini1 | 12 | 5 | 1 | 18 |
| gemini2 | 14 | 4 | 0 | 18 |
| gpt | 0 | 0 | 18 | 18 |
| **Total** | 48 | 13 | 29 | 90 |

### Rodada 1, por nível

| Nível | funcional na primeira execução | funcional após ajuste mínimo | falha | total |
|---|---|---|---|---|
| básico | 6 | 1 | 3 | 10 |
| intermediário | 8 | 0 | 2 | 10 |
| avançado | 2 | 2 | 6 | 10 |
| **Total** | 16 | 3 | 11 | 30 |

### Rodada 1, por modelo

| Modelo | funcional na primeira execução | funcional após ajuste mínimo | falha | total |
|---|---|---|---|---|
| claude | 4 | 1 | 1 | 6 |
| deepseek | 2 | 1 | 3 | 6 |
| gemini1 | 4 | 1 | 1 | 6 |
| gemini2 | 6 | 0 | 0 | 6 |
| gpt | 0 | 0 | 6 | 6 |
| **Total** | 16 | 3 | 11 | 30 |

### Rodada 2, por nível

| Nível | funcional na primeira execução | funcional após ajuste mínimo | falha | total |
|---|---|---|---|---|
| básico | 8 | 0 | 2 | 10 |
| intermediário | 8 | 0 | 2 | 10 |
| avançado | 2 | 3 | 5 | 10 |
| **Total** | 18 | 3 | 9 | 30 |

### Rodada 2, por modelo

| Modelo | funcional na primeira execução | funcional após ajuste mínimo | falha | total |
|---|---|---|---|---|
| claude | 4 | 1 | 1 | 6 |
| deepseek | 4 | 0 | 2 | 6 |
| gemini1 | 4 | 2 | 0 | 6 |
| gemini2 | 6 | 0 | 0 | 6 |
| gpt | 0 | 0 | 6 | 6 |
| **Total** | 18 | 3 | 9 | 30 |

### Rodada 3, por nível

| Nível | funcional na primeira execução | funcional após ajuste mínimo | falha | total |
|---|---|---|---|---|
| básico | 6 | 2 | 2 | 10 |
| intermediário | 8 | 0 | 2 | 10 |
| avançado | 0 | 5 | 5 | 10 |
| **Total** | 14 | 7 | 9 | 30 |

### Rodada 3, por modelo

| Modelo | funcional na primeira execução | funcional após ajuste mínimo | falha | total |
|---|---|---|---|---|
| claude | 4 | 1 | 1 | 6 |
| deepseek | 4 | 0 | 2 | 6 |
| gemini1 | 4 | 2 | 0 | 6 |
| gemini2 | 2 | 4 | 0 | 6 |
| gpt | 0 | 0 | 6 | 6 |
| **Total** | 14 | 7 | 9 | 30 |

## Tabela final: modelo × nível × rodada

Cada célula traz o pedido simples / pedido específico.

| Modelo | Nível | Rodada 1 | Rodada 2 | Rodada 3 |
|---|---|---|---|---|
| claude | básico | primeira execução / primeira execução | primeira execução / primeira execução | primeira execução / primeira execução |
| claude | intermediário | primeira execução / primeira execução | primeira execução / primeira execução | primeira execução / primeira execução |
| claude | avançado | após ajuste / falha | após ajuste / falha | após ajuste / falha |
| deepseek | básico | falha / após ajuste | primeira execução / primeira execução | primeira execução / primeira execução |
| deepseek | intermediário | primeira execução / primeira execução | primeira execução / primeira execução | primeira execução / primeira execução |
| deepseek | avançado | falha / falha | falha / falha | falha / falha |
| gemini1 | básico | primeira execução / primeira execução | primeira execução / primeira execução | primeira execução / primeira execução |
| gemini1 | intermediário | primeira execução / primeira execução | primeira execução / primeira execução | primeira execução / primeira execução |
| gemini1 | avançado | após ajuste / falha | após ajuste / após ajuste | após ajuste / após ajuste |
| gemini2 | básico | primeira execução / primeira execução | primeira execução / primeira execução | após ajuste / após ajuste |
| gemini2 | intermediário | primeira execução / primeira execução | primeira execução / primeira execução | primeira execução / primeira execução |
| gemini2 | avançado | primeira execução / primeira execução | primeira execução / primeira execução | após ajuste / após ajuste |
| gpt | básico | falha / falha | falha / falha | falha / falha |
| gpt | intermediário | falha / falha | falha / falha | falha / falha |
| gpt | avançado | falha / falha | falha / falha | falha / falha |
