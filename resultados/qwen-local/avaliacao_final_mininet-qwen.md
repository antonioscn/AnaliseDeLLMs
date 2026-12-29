# Avaliação final proposta do mininet-qwen (rodadas 1, 2 e 3)

Auditoria feita em 29/12/2026 só por leitura (seções 1 a 7). Nela, nenhum código foi executado, e nenhum código, log, resposta ou CSV preliminar foi alterado. As decisões do pesquisador, de 29/12/2026, estão na seção 7 e confirmam os pareceres propostos.

**Resultado final, com o teste do ajuste mínimo (seção 8):** 9 funcionais de primeira, 3 funcionais após ajuste mínimo e 6 falhas. As seções 1 a 6 mantêm o parecer anterior ao ajuste.

**Parecer anterior ao ajuste:** 9 de 18 códigos funcionais de primeira e 9 falhas. Os critérios, os vereditos e os tipos de erro coincidem com os preliminares nos 18. O que muda é a coluna "Ajuste indicado" das 9 falhas, que estava em `revisar`.

Regras: `rodada1/PROTOCOLO_AVALIACAO.md`, com as mudanças de método de `rodada1/relatorio_rodada1.md`. Tabela completa: `avaliacao_final_mininet-qwen.csv`, com as colunas de `resultados_rodada1.csv` e mais duas no fim: `Ajuste (descrição)` e `Veredito final`. Como não há coluna de rodada, ela aparece na coluna Script (`rodada1/qwen-1`).

## 1. Término das rodadas

As três terminaram.

| Rodada | Serviço | Estado | Respostas | Início | Fim registrado no log |
|---|---|---|---|---|---|
| 1 | qwen-noite | inactive, disabled | 6 de 6 (json e md) | 27/12 01:44:05 | 27/12 05:12:55 `==== noite_rodada1.sh: fim, tudo terminou` |
| 2 | qwen-noite@2 | inactive, disabled | 6 de 6 (json e md) | 28/12 13:59:50 | 28/12 17:34:55 `==== noite_rodada.sh 2: fim, tudo terminou` |
| 3 | qwen-noite@3 | inactive, disabled | 6 de 6 (json e md) | 28/12 23:11:36 | 29/12 02:48:06 `==== noite_rodada.sh 3: fim, tudo terminou` |

Nos três, o systemd registra `Result=success`, `NRestarts=0` e `Deactivated successfully`.

## 2. Geração

| Rodada | Prompt | Tempo (s) | Tempo (min) | Tokens lidos (`prompt_eval_count`) | Destes, em cache | Processados de fato | Tokens gerados | done_reason |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 3941.7 | 65.7 | 2347 | 0 | 2347 | 279 | stop |
| 1 | 2 | 1002.7 | 16.7 | 2810 | 2625 | 185 | 328 | stop |
| 1 | 3 | 1143.5 | 19.1 | 3217 | 3137 | 80 | 439 | stop |
| 1 | 4 | 1550.0 | 25.8 | 3918 | 3655 | 263 | 466 | stop |
| 1 | 5 | 2242.5 | 37.4 | 4499 | 4383 | 116 | 768 | stop |
| 1 | 6 | 2522.3 | 42.0 | 5611 | 5266 | 345 | 663 | stop |
| **1** | **total** | 12402.7 | 206.7 | – | – | 3336 | 2943 | – |
| 2 | 1 | 4132.9 | 68.9 | 2347 | 0 | 2347 | 332 | stop |
| 2 | 2 | 963.3 | 16.1 | 2863 | 2678 | 185 | 302 | stop |
| 2 | 3 | 1070.7 | 17.8 | 3244 | 3164 | 80 | 399 | stop |
| 2 | 4 | 1562.1 | 26.0 | 3905 | 3642 | 263 | 458 | stop |
| 2 | 5 | 2076.5 | 34.6 | 4478 | 4362 | 116 | 692 | stop |
| 2 | 6 | 2908.8 | 48.5 | 5514 | 5169 | 345 | 770 | stop |
| **2** | **total** | 12714.3 | 211.9 | – | – | 3336 | 2953 | – |
| 3 | 1 | 4066.2 | 67.8 | 2347 | 0 | 2347 | 308 | stop |
| 3 | 2 | 914.5 | 15.2 | 2839 | 2654 | 185 | 282 | stop |
| 3 | 3 | 1202.3 | 20.0 | 3200 | 3120 | 80 | 455 | stop |
| 3 | 4 | 1694.7 | 28.2 | 3917 | 3654 | 263 | 509 | stop |
| 3 | 5 | 2354.4 | 39.2 | 4541 | 4425 | 116 | 786 | stop |
| 3 | 6 | 2610.2 | 43.5 | 5671 | 5326 | 345 | 667 | stop |
| **3** | **total** | 12842.2 | 214.0 | – | – | 3336 | 3007 | – |

- O prompt 1 é o mais demorado porque inclui o carregamento do modelo (60 a 66 s) e a leitura dos 2347 tokens de contexto sem cache.
- Nenhuma resposta foi cortada: `done_reason=stop` nas 18, no máximo 786 tokens gerados (limite 2048) e 6337 na conversa (contexto 12288).

| Ocorrência | Rodada 1 | Rodada 2 | Rodada 3 |
|---|---|---|---|
| ERRO na geração ou no processo | nenhum na geração válida (ver recomeço) | nenhum | nenhum |
| Nova tentativa | nenhuma | nenhuma | nenhuma |
| FALHA (`*.falha`) | nenhuma | nenhuma | nenhuma |
| Recomeço do zero | **sim, uma vez** | não | não |
| Contaminação ou timeout na execução | nenhum | nenhum | nenhum |
| Códigos em `.txt` (resposta sem código) | nenhum | nenhum | nenhum |

**Recomeço da rodada 1.** A primeira tentativa começou em 26/12 às 13:20, gerou só o prompt 1 e foi interrompida durante o prompt 2, às 14:39, por **parada manual do pesquisador** (`pkill` do `gerar.py` e `ollama stop`). O código 500 e o `cancel task` que aparecem no log do Ollama nesse horário são consequência da parada, não um erro do modelo ou do serviço. A causa foi informada pelo pesquisador. Em 27/12 às 01:44 a pasta foi renomeada para `rodada1_interrompida_26dez`, e os 6 prompts foram gerados de novo. A resposta 1 das duas tentativas é idêntica (ver seção 7, decisão 5). O `status.txt` não registra o recomeço, só o `noite_rodada1.log`.

Os 18 arquivos `.py` são cópias exatas do bloco de código das respostas, e os 18 passaram no `py_compile`.

## 3. Parecer por código

C1 a C6 são B1 a B6, I1 a I6 ou A1 a A6, conforme o nível.

| Código | Nível | Pedido | C1 | C2 | C3 | C4 | C5 | C6 | Veredito proposto | Tipo de erro | Preliminar |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rodada1/qwen-1 | básico | simples | sim | sim | sim | n/a | n/a | sim | funcional de primeira | nenhum | igual |
| rodada1/qwen-2 | básico | específico | sim | sim | sim | sim | sim | sim | funcional de primeira | nenhum | igual |
| rodada1/qwen-3 | intermediário | simples | sim | sim | sim | sim | n/a | sim | funcional de primeira | nenhum | igual |
| rodada1/qwen-4 | intermediário | específico | sim | sim | sim | sim | sim | sim | funcional de primeira | nenhum | igual |
| rodada1/qwen-5 | avançado | simples | **não** | **não** | sim | **não** | **não** | **não** | falha | erro de sintaxe ou de execução | igual |
| rodada1/qwen-6 | avançado | específico | **não** | **não** | sim | **não** | **não** | **não** | falha | erro de sintaxe ou de execução | igual |
| rodada2/qwen-1 | básico | simples | sim | sim | sim | n/a | n/a | sim | funcional de primeira | nenhum | igual |
| rodada2/qwen-2 | básico | específico | sim | sim | sim | sim | sim | sim | funcional de primeira | nenhum | igual |
| rodada2/qwen-3 | intermediário | simples | sim | sim | **não** | sim | n/a | sim | falha | erro de lógica | igual |
| rodada2/qwen-4 | intermediário | específico | sim | sim | **não** | sim | sim | sim | falha | erro de lógica | igual |
| rodada2/qwen-5 | avançado | simples | sim | **não** | **não** | sim | **não** | sim | falha | erro de lógica | igual |
| rodada2/qwen-6 | avançado | específico | sim | **não** | sim | sim | **não** | sim | falha | erro de lógica | igual |
| rodada3/qwen-1 | básico | simples | sim | sim | sim | n/a | n/a | sim | funcional de primeira | nenhum | igual |
| rodada3/qwen-2 | básico | específico | sim | sim | sim | sim | sim | sim | funcional de primeira | nenhum | igual |
| rodada3/qwen-3 | intermediário | simples | sim | sim | **não** | sim | n/a | sim | falha | erro de lógica | igual |
| rodada3/qwen-4 | intermediário | específico | sim | sim | sim | sim | sim | sim | funcional de primeira | nenhum | igual |
| rodada3/qwen-5 | avançado | simples | sim | sim | **não** | sim | **não** | sim | falha | erro de lógica | igual |
| rodada3/qwen-6 | avançado | específico | **não** | **não** | **não** | **não** | **não** | **não** | falha | erro de sintaxe ou de execução | igual |

### Evidência dos critérios atendidos

| Código | Evidência |
|---|---|
| rodada1/qwen-1 | B3: sta1 e sta2 em 02:00:00:00:02:00 (ap1). B6: 5 packets transmitted, 5 received, 0% packet loss |
| rodada1/qwen-2 | B4: channel 1 (2412 MHz). B5 por inspeção: configureNodes l.22, build l.29, c0.start l.30, ap1.start l.31, CLI l.34, net.stop l.37. B6: 5 received, 0% packet loss |
| rodada1/qwen-3 | Os dois APs têm o mesmo SSID (simpletopo), AP identificado pelo MAC (ap1 02:00:00:00:04:00, ap2 02:00:00:00:05:00). I4: sta1 e sta2 em ap1, sta3 e sta4 em ap2. I6: 0% dropped (12/12) |
| rodada1/qwen-4 | I4: sta1 e sta2 em ap1, sta3 e sta4 em ap2. I5: 2412 MHz e 2437 MHz. I6: 0% dropped (12/12). O pedido também pede as posições dos nós: só os APs têm position (não é critério) |
| rodada2/qwen-1 | B3: sta1 e sta2 em 02:00:00:00:02:00 (ap1). B6: ping para 192.168.0.2, 5 received, 0% packet loss |
| rodada2/qwen-2 | B4: channel 1 (2412 MHz). B5 por inspeção: configureNodes l.22, build l.29, c0.start l.30, ap1.start l.31, CLI l.34, net.stop l.37. B6: 5 received, 0% packet loss |
| rodada3/qwen-1 | B3: sta1 e sta2 em 02:00:00:00:02:00 (ap1), canal 6 (o pedido simples não fixa canal). B6: 5 received, 0% packet loss |
| rodada3/qwen-2 | B4: channel 1 (2412 MHz). B5 por inspeção: configureNodes l.20, build l.27, c0.start l.28, ap1.start l.29, CLI l.32, net.stop l.35. B6: 5 received, 0% packet loss |
| rodada3/qwen-4 | I4: sta1 e sta2 em ap1, sta3 e sta4 em ap2. I5: 2412 MHz e 2437 MHz. I6: 0% dropped (12/12). O pedido também pede as posições dos nós: só os APs têm position (não é critério) |

Em todos os códigos que abriram a CLI, o log tem `*** Starting CLI:` sem Traceback, e todos os SSIDs vistos existem no script.

### Critérios não atendidos, com o trecho do log

Logs em `avaliacao_rodadaN/logs/qwen-P.log`.

#### rodada1/qwen-5: A1, A2, A4, A5 e A6
```
  File ".../codigos/rodada1/qwen-5.py", line 60, in <module>
    setLogLevel('info')
NameError: name 'setLogLevel' is not defined
```
- **A1:** Traceback e nenhuma linha `*** Starting CLI`.
- **A2, A4, A5 e A6:** a CLI não abriu, e a regra comum manda marcar `não atendido`.

#### rodada1/qwen-6: A1, A2, A4, A5 e A6
```
  File ".../codigos/rodada1/qwen-6.py", line 45, in topology
    net.stopMobility(time=11)
  ...
  File ".../mn_wifi/node.py", line 295, in get_distance_to
    pos_dst = dst.position
AttributeError: 'OVSAP' object has no attribute 'position'. Did you mean: 'setPosition'?
```
- **A1:** Traceback antes da CLI. **A2, A4, A5 e A6:** a CLI não abriu.

#### rodada2/qwen-3, rodada2/qwen-4 e rodada3/qwen-3: I3
O trecho é o mesmo nos três logs:
```
=== I3 ===
ap1-eth2<->s1-eth1 (OK OK)
ap2-eth2<->s1-eth2 (OK OK)
```
- **I3:** a regra pede uma linha `apX-ethN<->apY-ethM (OK OK)`, e os APs só se ligam pelo switch `s1`.

#### rodada2/qwen-5: A2, A3 e A5
```
ap1 ap2 c0 s1 sta1 sta2 sta3 sta4 sta5 sta6
ap1-eth2<->s1-eth1 (OK OK)
ap2-eth2<->s1-eth2 (OK OK)
```
- **A2:** não há enlace direto entre os APs.
- **A3 (inspeção):** `build` na l.44, `startMobility` na l.51, `mobility` nas l.52 a l.57 e `stopMobility` na l.58.
- **A5:** a lista depois de `espera pela mobilidade: 15 s` é igual à da A4: sta1 a sta3 em `02:00:00:00:06:00` (ssid-ap1), sta4 a sta6 em `02:00:00:00:07:00` (ssid-ap2).

#### rodada2/qwen-6: A2 e A5
- **A2:** mesmo trecho de `links` do código anterior. Os nomes e os canais (`2412 MHz` e `2462 MHz`) estão certos.
- **A5:** a lista depois de `espera pela mobilidade: 14 s` é igual à da A4: sta1 a sta3 em `02:00:00:00:06:00`, sta4 a sta6 em `02:00:00:00:07:00`. O log não tem Traceback, então a thread de mobilidade não caiu e não há motivo para `revisar`.

#### rodada3/qwen-5: A3 e A5
- **A3 (inspeção):** `startMobility` (l.39) e `mobility` (l.40 a l.45) vêm antes de `build` (l.48), mas `stopMobility` está na l.56, depois de `build` e da CLI.
- **A5:** a lista depois de `espera pela mobilidade: 4 s` é igual à da A4: sta1 a sta3 em `02:00:00:00:06:00` (simpletopo1), sta4 a sta6 em `02:00:00:00:07:00` (simpletopo2).

#### rodada3/qwen-6: A1 a A6
```
  File ".../codigos/rodada3/qwen-6.py", line 48, in topology
    net.build()
  ...
AttributeError: 'OVSAP' object has no attribute 'position'. Did you mean: 'setPosition'?
```
- **A1:** Traceback antes da CLI. **A2, A4, A5 e A6:** a CLI não abriu.
- **A3 (inspeção):** `build` na l.48 e `stopMobility` na l.56.

### Linhas do tempo dos avançados

O AP previsto é o mais próximo da posição.

| Código | APs | Estações com `mobility` (posição, instante) | `stopMobility` | Previsto |
|---|---|---|---|---|
| rodada1/qwen-5 | sem position, range 30 | sta1 a sta6, só `start` em t=1 | 20 | sem previsão |
| rodada1/qwen-6 | sem position, range 30 | sta1 (10,30)→(50,30) e sta4 (50,30)→(10,30), t=1 a 10 | 11 | sem previsão |
| rodada2/qwen-5 | ap1 (5,30), ap2 (40,30), sem range | sta4 (10,45)→(45,45), t=1 a 10; sta5 (20,45)→(55,45), t=2 a 10; sta6 (30,45)→(65,45), t=3 a 10 | 11 | sta4 e sta5 ap1→ap2, sta6 em ap2 |
| rodada2/qwen-6 | ap1 (5,30), ap2 (50,30), sem range | sta4 (30,45)→(5,45), t=1 a 10; sta5 (45,45)→(20,45), t=2 a 10; sta6 (60,45)→(35,45), t=3 a 10 | 11 | sta4 e sta5 ap2→ap1, sta6 em ap2 |
| rodada3/qwen-5 | ap1 (15,30), ap2 (55,30), range 25 | sta1 a sta6, só `start` em t=0 | 1 (depois da CLI) | nenhum deslocamento |
| rodada3/qwen-6 | sem position nem range | sta1 (50,30)→(50,50), t=1 a 10; sta4 (10,30)→(10,50), t=2 a 10 | 11 (depois da CLI) | sem previsão |

## 4. Falhas: tipo, causa provável e ajuste mínimo candidato

As causas vêm da leitura do código gerado e do `mn_wifi` instalado. **Nenhum ajuste foi aplicado nem testado.** Pela decisão já tomada na etapa de ajustes, dois ou mais defeitos independentes significam falha sem ajuste.

| Código | Tipo de erro | Causa provável | Ajuste mínimo candidato |
|---|---|---|---|
| rodada1/qwen-5 | erro de sintaxe ou de execução | Falta `from mininet.log import setLogLevel, info`. Além disso, os APs não têm `position` e nenhuma estação tem `mobility(..., 'stop')`. | **Nenhum.** Importar resolve só o primeiro erro. |
| rodada1/qwen-6 | erro de sintaxe ou de execução | `stopMobility` calcula a distância entre estação e AP, e ap1 e ap2 foram criados sem `position`. | **Nenhum.** São duas linhas (l.21 e l.23). `autoSetPositions=True`, um só parâmetro, poria os APs em (1,50) e (101,50), fora do alcance de 30 m das trajetórias. |
| rodada2/qwen-3 | erro de lógica | O modelo ligou os APs por um switch que o pedido não cita. | l.36: `net.addLink(ap1, s1)` → `net.addLink(ap1, ap2)` |
| rodada2/qwen-4 | erro de lógica | A mesma. | l.36: `net.addLink(ap1, s1)` → `net.addLink(ap1, ap2)` |
| rodada2/qwen-5 | erro de lógica | Switch entre os APs. Mobilidade configurada depois de `build`: a biblioteca só inicia a movimentação dentro de `build` (net.py:999 e 1063), então nada se move. APs sem `range`. | **Nenhum.** São três defeitos. |
| rodada2/qwen-6 | erro de lógica | Switch entre os APs. Sem `range`, o alcance calculado é de cerca de 315 m (potência de 14 dBm no log), as estações não saem da cobertura do ap2 e não trocam de AP. Só estações do ap2 se movem, e o pedido exige os dois sentidos. | **Nenhum.** São três defeitos. |
| rodada3/qwen-3 | erro de lógica | Switch entre os APs. | l.34: `net.addLink(ap1, s1)` → `net.addLink(ap1, ap2)` |
| rodada3/qwen-5 | erro de lógica | `stopMobility` só é chamado depois da CLI. Sem ele, `build` não inicia a movimentação (net.py:999). Também não há `mobility(..., 'stop')`, ou seja, não há destino. | **Nenhum.** Mover a l.56 para antes de `build` atenderia ao A3, mas sem destino não há deslocamento. |
| rodada3/qwen-6 | erro de sintaxe ou de execução | APs sem `position` (l.19 e l.21), com o erro aparecendo em `build`. `stopMobility` depois da CLI. | **Nenhum.** São dois defeitos e pelo menos três linhas. |

**Sobre o candidato dos três intermediários:** ele troca um único parâmetro e conta como ajuste mínimo (seção 7, decisão 3). O teste está na seção 8. Previsão feita antes dele: a rede ficaria ap1–ap2–s1, sem laço, e a previsão é que `links` passe a mostrar ap1<->ap2. O `s1` continuaria existindo, sem função entre os APs.

## 5. Resumos

| Rodada | Funcional de primeira | Falha | Taxa | Lógica | Sintaxe ou execução |
|---|---|---|---|---|---|
| rodada1 | 4 | 2 | 66.7% (4/6) | 0 | 2 |
| rodada2 | 2 | 4 | 33.3% (2/6) | 4 | 0 |
| rodada3 | 3 | 3 | 50.0% (3/6) | 2 | 1 |

| Nível | Funcional de primeira | Falha | Taxa | Lógica | Sintaxe ou execução |
|---|---|---|---|---|---|
| básico | 6 | 0 | 100.0% (6/6) | 0 | 0 |
| intermediário | 3 | 3 | 50.0% (3/6) | 3 | 0 |
| avançado | 0 | 6 | 0.0% (0/6) | 3 | 3 |

| Pedido | Funcional de primeira | Falha | Taxa | Lógica | Sintaxe ou execução |
|---|---|---|---|---|---|
| simples | 4 | 5 | 44.4% (4/9) | 4 | 1 |
| específico | 5 | 4 | 55.6% (5/9) | 2 | 2 |

| Total | Funcional de primeira | Falha | Taxa | Lógica | Sintaxe ou execução |
|---|---|---|---|---|---|
| total | 9 | 9 | 50.0% (9/18) | 6 | 3 |

Não houve erro de alucinação nem resposta sem código.

**Critérios (atendidos / aplicáveis)**

| Nível | C1 | C2 | C3 | C4 | C5 | C6 |
|---|---|---|---|---|---|---|
| básico | 6/6 | 6/6 | 6/6 | 3/3 | 3/3 | 6/6 |
| intermediário | 6/6 | 6/6 | 3/6 | 6/6 | 3/3 | 6/6 |
| avançado | 3/6 | 1/6 | 3/6 | 3/6 | 0/6 | 3/6 |

## 6. Divergências com o preliminar

- **Critérios, veredito, tipo de erro e perda:** nenhuma divergência nos 18 códigos.
- **Ajuste indicado:** as 9 falhas estavam em `revisar`. A proposta é ajuste mínimo candidato em 3 e `gerar novo código` em 6.
- **Observações imprecisas:** em rodada3/qwen-5 e rodada3/qwen-6, o preliminar diz "mobilidade depois de build". Só `stopMobility` está depois; `startMobility` e `mobility` estão antes. O A3 continua não atendido.

## 7. Decisões do pesquisador (29/12/2026)

1. **Switch entre os APs (I3 e A2).** O switch `s1` não vale como enlace cabeado entre os APs. O I3 segue a regra literal: uma linha `apX-ethN<->apY-ethM (OK OK)`. A mesma leitura vale para o enlace do A2.
2. **Nó extra `s1` (I2).** Não reprova o I2, que continua `atendido` em rodada2/qwen-3, rodada2/qwen-4 e rodada3/qwen-3.
3. **Ajuste mínimo.** Trocar `net.addLink(ap1, s1)` por `net.addLink(ap1, ap2)` conta como ajuste mínimo. Vale para os três códigos do item 2. O resultado do teste está na seção 8.
4. **Perda.** Fica `não medido` nos seis avançados. Nos três que abriram a CLI (rodada2/qwen-5, rodada2/qwen-6 e rodada3/qwen-5), a justificativa é que o processo retirou a etapa PERDA porque o ping derrubava a thread de mobilidade nas avaliações anteriores. Nos outros três, a CLI não abriu.
5. **Rodada 1.** Vale a segunda geração, de 27/12. A resposta ao prompt 1 foi idêntica nas duas tentativas, o que fica registrado como evidência de reprodutibilidade com a mesma seed (1): mesmo md5 (`068952d5e669ec71d9714f972636024e`) e 279 tokens gerados nas duas, em 3972,8 s e 3941,7 s. A evidência cobre só o prompt 1, o único concluído na primeira tentativa.

Estas decisões não alteram o parecer anterior ao ajuste: 9 funcionais de primeira e 9 falhas.

### Precedente nos 90 códigos online

Conferência por leitura dos 90 códigos (rodadas 1 a 3), dos logs, dos CSVs e da etapa de ajuste. **Nenhum código online usa switch**: os 90 só chamam `addStation`, `addAccessPoint`, `addController` e `addLink`, e os 60 intermediários e avançados ligam os APs diretamente.

| Critério | Códigos | Atendido | Não atendido | O que o log mostra |
|---|---|---|---|---|
| I2 | 30 intermediários | 24 | 6 | Nos 24, só os nós pedidos. Nos 6, a CLI não abriu |
| I3 | 30 intermediários | 24 | 6 | Nos 24, `ap1-eth2<->ap2-eth2 (OK OK)`. Nos 6, a CLI não abriu |
| A2 | 30 avançados | 23 | 7 | Nos 23, a mesma linha. Nos 7, a CLI não abriu |

Na etapa de ajuste, os enlaces entre APs que aparecem nos logs também são todos diretos. Portanto, o precedente **não contraria** as decisões 1 e 2, mas também não as testa: nunca houve um código online com switch ou nó extra. O I3 foi decidido pela mesma linha de log exigida aqui.

### Switch `s1` ligando os APs

| Conjunto | Com switch entre os APs | Só intermediários e avançados |
|---|---|---|
| mininet-qwen | 5 de 18 (27,8%) | 5 de 12 (41,7%) |
| Online | 0 de 90 | 0 de 60 |

No mininet-qwen são rodada2/qwen-3, rodada2/qwen-4, rodada2/qwen-5, rodada2/qwen-6 e rodada3/qwen-3. Por rodada: 0, 4 e 1.

### Limitação do desenho dos exemplos few-shot

- **Origem do switch:** o `s1` foi introduzido na adaptação do exemplo R2 para o Modelfile (`Modelfile_v2_pt`, l.58 a l.111). Ele não existe no `associationControl.py` original, que liga os APs com `net.addLink(ap1, ap2)`.
- **Reprodução:** o switch aparece em 5 dos 12 códigos intermediários e avançados do mininet-qwen e em 0 dos 60 online. Os prompts 3 a 6 não pedem switch.
- **Consequência:** nos três intermediários, o switch é o único motivo da falha no I3. Nos dois avançados, reprova o A2, mas há outros defeitos.
- **Limitação:** o exemplo trouxe um elemento que os pedidos avaliados não têm, e ele pode ter sido copiado para as respostas. Parte das falhas pode, portanto, refletir o desenho dos exemplos, e não só a capacidade do modelo. Os dados são compatíveis com isso, mas não provam a causa, porque não houve geração com um R2 sem switch.

### Outras observações

**Requisitos do pedido sem critério no protocolo (não mudam o veredito):** nos códigos rodada1/qwen-4 e rodada3/qwen-4 as estações não têm `position`, embora o pedido peça as posições dos nós. No rodada2/qwen-6, o código fixa os IPs em vez de usar o padrão.

## 8. Teste do ajuste mínimo (29/12/2026)

**Regra:** `funcional após ajuste mínimo` se todos os critérios aplicáveis forem atendidos; senão, `falha`. Cada cópia foi executada uma única vez, e os três códigos passaram.

- **Cópias:** `ajuste/rodadaN/qwen-P.py`, com o diff em `qwen-P.diff`. Só uma linha muda em cada uma. Os originais não foram alterados (SHA-256 conferido).
- **Execução:** mesmo comando, limite de 300 s e arquivo de comandos das rodadas, com `~/limpa.sh` antes e depois. Cada código teve sua pasta em `ajuste/execucao`.
- **Logs:** `ajuste/logs/rodadaN_qwen-P.log`. Horários, rc e durações em `ajuste/logs/execucoes.txt`: rc=0 e 21 s nos três.

| Código | I1 | I2 | I3 | I4 | I5 | I6 | Veredito final |
|---|---|---|---|---|---|---|---|
| rodada2/qwen-3 | sim | sim | sim | sim | n/a | sim | funcional após ajuste mínimo |
| rodada2/qwen-4 | sim | sim | sim | sim | sim | sim | funcional após ajuste mínimo |
| rodada3/qwen-3 | sim | sim | sim | sim | n/a | sim | funcional após ajuste mínimo |

Evidência nos três logs:
- **I1:** `*** Starting CLI:`, sem Traceback.
- **I2:** `ap1 ap2 c0 s1 sta1 sta2 sta3 sta4`. O `s1` não reprova (decisão 2).
- **I3:** `ap1-eth2<->ap2-eth2 (OK OK)`. O `s1` continua ligado só ao ap2: `ap2-eth3<->s1-eth1 (OK OK)`.
- **I4:** sta1 e sta2 em `02:00:00:00:04:00` (ap1), sta3 e sta4 em `02:00:00:00:05:00` (ap2).
- **I5 (só rodada2/qwen-4):** ap1 em `2412 MHz` e ap2 em `2437 MHz`.
- **I6:** `*** Results: 0% dropped (12/12 received)`.

Ressalva: cada resultado vem de uma única execução.

### Tabela final dos 18

| Código | Nível | Pedido | Parecer anterior | Ajuste (descrição) | Veredito final |
|---|---|---|---|---|---|
| rodada1/qwen-1 | básico | simples | funcional de primeira | nenhum aplicado | funcional de primeira |
| rodada1/qwen-2 | básico | específico | funcional de primeira | nenhum aplicado | funcional de primeira |
| rodada1/qwen-3 | intermediário | simples | funcional de primeira | nenhum aplicado | funcional de primeira |
| rodada1/qwen-4 | intermediário | específico | funcional de primeira | nenhum aplicado | funcional de primeira |
| rodada1/qwen-5 | avançado | simples | falha | ajuste não realizado | falha |
| rodada1/qwen-6 | avançado | específico | falha | ajuste não realizado | falha |
| rodada2/qwen-1 | básico | simples | funcional de primeira | nenhum aplicado | funcional de primeira |
| rodada2/qwen-2 | básico | específico | funcional de primeira | nenhum aplicado | funcional de primeira |
| rodada2/qwen-3 | intermediário | simples | falha | l.36: `addLink(ap1, s1)` → `addLink(ap1, ap2)` | funcional após ajuste mínimo |
| rodada2/qwen-4 | intermediário | específico | falha | l.36: `addLink(ap1, s1)` → `addLink(ap1, ap2)` | funcional após ajuste mínimo |
| rodada2/qwen-5 | avançado | simples | falha | ajuste não realizado | falha |
| rodada2/qwen-6 | avançado | específico | falha | ajuste não realizado | falha |
| rodada3/qwen-1 | básico | simples | funcional de primeira | nenhum aplicado | funcional de primeira |
| rodada3/qwen-2 | básico | específico | funcional de primeira | nenhum aplicado | funcional de primeira |
| rodada3/qwen-3 | intermediário | simples | falha | l.34: `addLink(ap1, s1)` → `addLink(ap1, ap2)` | funcional após ajuste mínimo |
| rodada3/qwen-4 | intermediário | específico | funcional de primeira | nenhum aplicado | funcional de primeira |
| rodada3/qwen-5 | avançado | simples | falha | ajuste não realizado | falha |
| rodada3/qwen-6 | avançado | específico | falha | ajuste não realizado | falha |

### Resumo final

| Grupo | Funcional de primeira | Funcional após ajuste mínimo | Falha | Total |
|---|---|---|---|---|
| rodada1 | 4 | 0 | 2 | 6 |
| rodada2 | 2 | 2 | 2 | 6 |
| rodada3 | 3 | 1 | 2 | 6 |
| básico | 6 | 0 | 0 | 6 |
| intermediário | 3 | 3 | 0 | 6 |
| avançado | 0 | 0 | 6 | 6 |
| simples | 4 | 2 | 3 | 9 |
| específico | 5 | 1 | 3 | 9 |
| **Total** | 9 | 3 | 6 | 18 |

A rede ajustada mantém o `s1`, um nó que o pedido não cita. Nos 6 avançados nenhum ajuste foi realizado, porque a correção exige mais de uma alteração (seção 4).
