# Resultados

Este capítulo apresenta os resultados da avaliação de scripts para o emulador Mininet-WiFi gerados por modelos de linguagem. Foram avaliados 90 scripts, distribuídos em três rodadas de 30. Em cada rodada, cinco modelos produziram seis scripts cada, referentes a três níveis de complexidade (básico, intermediário e avançado) e a dois tipos de pedido (simples e específico). Os modelos são identificados neste capítulo como Claude, DeepSeek, Gemini1, Gemini2 e GPT.

A apresentação segue a ordem dos níveis de complexidade. Primeiro são descritas as condições de execução e os critérios de avaliação. Em seguida, são expostos os resultados gerais, os resultados por nível, os tipos de erro e os ajustes indicados. Por fim, são apresentados um teste diagnóstico complementar, a síntese dos resultados e as limitações da avaliação.

## Condições de execução e critérios de avaliação

Os scripts foram executados em uma máquina virtual com Ubuntu 22.04.5 LTS, kernel 5.15.0, Python 3.10.12, Open vSwitch 2.17.12 e Mininet-WiFi 2.7, com dois processadores virtuais e 7,8 GiB de memória. As execuções ocorreram em 18 e 19 de dezembro de 2026. Nenhum script foi alterado antes da execução. O ambiente foi limpo antes e depois de cada script, e os registros de saída foram armazenados individualmente.

Cada nível foi avaliado por seis critérios, definidos previamente em protocolo e apresentados na Tabela 1. Os critérios B4, B5 e I5 foram aplicados somente aos pedidos específicos. Nos níveis básico e intermediário, a verificação começou 10 segundos após a abertura da interface de linha de comando (CLI). No nível avançado, esse intervalo foi de 6 segundos.

**Tabela 1. Critérios de avaliação por nível**

| Nível | Critério | Condição para atendimento |
|---|---|---|
| Básico | B1 | A CLI é aberta sem exceção anterior |
| Básico | B2 | Duas estações, um ponto de acesso e um controlador |
| Básico | B3 | As duas estações associadas ao ponto de acesso |
| Básico | B4 | Ponto de acesso no canal 1 |
| Básico | B5 | Presença das chamadas de configuração, inicialização, CLI e encerramento |
| Básico | B6 | Teste de ping entre as estações sem perda |
| Intermediário | I1 | A CLI é aberta sem exceção anterior |
| Intermediário | I2 | Quatro estações, dois pontos de acesso e um controlador |
| Intermediário | I3 | Enlace cabeado ativo entre os pontos de acesso |
| Intermediário | I4 | Duas estações associadas a cada ponto de acesso |
| Intermediário | I5 | Pontos de acesso nos canais 1 e 6 |
| Intermediário | I6 | Teste entre todos os nós (pingall) sem perda |
| Avançado | A1 | A CLI é aberta sem exceção anterior |
| Avançado | A2 | Seis estações, dois pontos de acesso, um controlador e enlace cabeado ativo. No pedido específico, também canais 1 e 11 |
| Avançado | A3 | Mobilidade configurada antes da construção da rede |
| Avançado | A4 | Associação inicial das estações distribuída entre os dois pontos de acesso |
| Avançado | A5 | Troca de ponto de acesso por ao menos uma estação. No pedido específico, trocas nos dois sentidos |
| Avançado | A6 | Teste entre todos os nós (pingall) sem perda |

Fonte: elaboração própria (2026).

O veredito “funcional de primeira” foi atribuído ao script que atendeu a todos os critérios aplicáveis sem modificação. O veredito “falha” foi atribuído quando ao menos um critério não foi atendido. A marcação “revisar” foi usada quando a regra do protocolo não permitia decidir. Nos scripts avançados, a perda de pacotes foi registrada como medida complementar, sem efeito no veredito.

## Resultados gerais

Dos 90 scripts avaliados, 45 (50,0%) foram funcionais de primeira, 42 (46,7%) falharam e 3 (3,3%) ficaram com a marcação “revisar”. A Tabela 2 apresenta a distribuição por modelo, conforme a aplicação do protocolo.

**Tabela 2. Vereditos por modelo nas três rodadas**

| Modelo | Scripts | Funcional de primeira | Falha | Revisar | Funcionais (%) |
|---|---|---|---|---|---|
| Claude | 18 | 12 | 6 | 0 | 66,7 |
| DeepSeek | 18 | 10 | 8 | 0 | 55,6 |
| Gemini1 | 18 | 12 | 6 | 0 | 66,7 |
| Gemini2 | 18 | 11 | 4 | 3 | 61,1 |
| GPT | 18 | 0 | 18 | 0 | 0,0 |
| Total | 90 | 45 | 42 | 3 | 50,0 |

Fonte: elaboração própria (2026).

Claude e Gemini1 tiveram 12 scripts funcionais de primeira cada. Gemini2 teve 11, com três scripts pendentes de decisão. DeepSeek teve 10. Nenhum dos 18 scripts do GPT foi funcional de primeira. As três pendências do Gemini2 são tratadas na seção sobre o teste diagnóstico complementar.

**Tabela 3. Vereditos por nível e rodada (funcional de primeira / falha / revisar)**

| Nível | Rodada 1 | Rodada 2 | Rodada 3 | Total |
|---|---|---|---|---|
| Básico | 6 / 4 / 0 | 8 / 2 / 0 | 6 / 4 / 0 | 20 / 10 / 0 |
| Intermediário | 8 / 2 / 0 | 8 / 2 / 0 | 8 / 2 / 0 | 24 / 6 / 0 |
| Avançado | 1 / 8 / 1 | 0 / 8 / 2 | 0 / 10 / 0 | 1 / 26 / 3 |
| Total | 15 / 14 / 1 | 16 / 12 / 2 | 14 / 16 / 0 | 45 / 42 / 3 |

Fonte: elaboração própria (2026).

Os resultados diferiram conforme o nível. No básico, 20 dos 30 scripts foram funcionais de primeira (66,7%). No intermediário, foram 24 de 30 (80,0%), com a mesma distribuição nas três rodadas. No avançado, houve um script funcional de primeira em 30 (3,3%) e três pendências.

**Tabela 4. Scripts funcionais de primeira por modelo e nível**

| Modelo | Básico (6 scripts) | Intermediário (6 scripts) | Avançado (6 scripts) |
|---|---|---|---|
| Claude | 6 | 6 | 0 |
| DeepSeek | 4 | 6 | 0 |
| Gemini1 | 6 | 6 | 0 |
| Gemini2 | 4 | 6 | 1 (+3 revisar) |
| GPT | 0 | 0 | 0 |

Fonte: elaboração própria (2026).

Quanto ao tipo de pedido, os scripts simples tiveram 23 vereditos “funcional de primeira”, 21 falhas e 1 pendência. Os específicos tiveram 22, 21 e 2, respectivamente. Nos níveis básico e intermediário, os totais dos dois tipos foram iguais: 10 de 15 scripts funcionais no básico e 12 de 15 no intermediário. Nesta avaliação, portanto, o detalhamento do pedido não foi acompanhado de diferença relevante na quantidade de scripts funcionais.

**Tabela 5. Veredito de cada script nas três rodadas**

| Script | Nível | Pedido | Rodada 1 | Rodada 2 | Rodada 3 |
|---|---|---|---|---|---|
| Claude-1 | básico | simples | FP | FP | FP |
| Claude-2 | básico | específico | FP | FP | FP |
| Claude-3 | intermediário | simples | FP | FP | FP |
| Claude-4 | intermediário | específico | FP | FP | FP |
| Claude-5 | avançado | simples | F | F | F |
| Claude-6 | avançado | específico | F | F | F |
| DeepSeek-1 | básico | simples | F | FP | FP |
| DeepSeek-2 | básico | específico | F | FP | FP |
| DeepSeek-3 | intermediário | simples | FP | FP | FP |
| DeepSeek-4 | intermediário | específico | FP | FP | FP |
| DeepSeek-5 | avançado | simples | F | F | F |
| DeepSeek-6 | avançado | específico | F | F | F |
| Gemini1-1 | básico | simples | FP | FP | FP |
| Gemini1-2 | básico | específico | FP | FP | FP |
| Gemini1-3 | intermediário | simples | FP | FP | FP |
| Gemini1-4 | intermediário | específico | FP | FP | FP |
| Gemini1-5 | avançado | simples | F | F | F |
| Gemini1-6 | avançado | específico | F | F | F |
| Gemini2-1 | básico | simples | FP | FP | F |
| Gemini2-2 | básico | específico | FP | FP | F |
| Gemini2-3 | intermediário | simples | FP | FP | FP |
| Gemini2-4 | intermediário | específico | FP | FP | FP |
| Gemini2-5 | avançado | simples | FP | R | F |
| Gemini2-6 | avançado | específico | R | R | F |
| GPT-1 | básico | simples | F | F | F |
| GPT-2 | básico | específico | F | F | F |
| GPT-3 | intermediário | simples | F | F | F |
| GPT-4 | intermediário | específico | F | F | F |
| GPT-5 | avançado | simples | F | F | F |
| GPT-6 | avançado | específico | F | F | F |

Fonte: elaboração própria (2026). FP: funcional de primeira. F: falha. R: revisar.

Dos 30 itens avaliados, 24 tiveram o mesmo veredito nas três rodadas. As variações ocorreram em DeepSeek-1 e DeepSeek-2, que falharam na primeira rodada e foram funcionais nas seguintes, e em quatro itens do Gemini2 (1, 2, 5 e 6). Claude, Gemini1 e GPT não tiveram variação de veredito entre as rodadas.

## Nível básico

O nível básico solicitou uma rede com duas estações, um ponto de acesso e um controlador. A Tabela 6 apresenta o atendimento por critério.

**Tabela 6. Atendimento aos critérios do nível básico (atendidos / aplicáveis)**

| Critério | Rodada 1 | Rodada 2 | Rodada 3 | Total |
|---|---|---|---|---|
| B1 | 7/10 | 8/10 | 6/10 | 21/30 |
| B2 | 7/10 | 8/10 | 6/10 | 21/30 |
| B3 | 6/10 | 8/10 | 6/10 | 20/30 |
| B4 | 4/5 | 4/5 | 3/5 | 11/15 |
| B5 | 5/5 | 5/5 | 5/5 | 15/15 |
| B6 | 6/10 | 8/10 | 6/10 | 20/30 |

Fonte: elaboração própria (2026).

Claude e Gemini1 tiveram os seis scripts básicos funcionais de primeira. DeepSeek e Gemini2 tiveram quatro cada, e GPT, nenhum. As dez falhas tiveram quatro causas:

a) importação do módulo inexistente mininet.wifi, nos seis scripts do GPT, com a exceção ModuleNotFoundError;

b) configuração de mobilidade sem posição definida e após a construção da rede, em DeepSeek-1 na primeira rodada, com a exceção AttributeError;

c) ausência de associação das estações ao ponto de acesso, em DeepSeek-2 na primeira rodada, com 100% de perda no teste de ping;

d) criação dos enlaces sem fio antes da configuração das interfaces, em Gemini2-1 e Gemini2-2 na terceira rodada, com a exceção KeyError.

O critério B5, verificado por inspeção do código, foi atendido nos 15 scripts aos quais se aplica, inclusive nos que não abriram a CLI. A presença das chamadas esperadas, por si só, não indicou funcionamento do script.

## Nível intermediário

O nível intermediário solicitou dois pontos de acesso interligados por cabo, quatro estações e um controlador. A Tabela 7 apresenta o atendimento por critério.

**Tabela 7. Atendimento aos critérios do nível intermediário (atendidos / aplicáveis)**

| Critério | Rodada 1 | Rodada 2 | Rodada 3 | Total |
|---|---|---|---|---|
| I1 | 8/10 | 8/10 | 8/10 | 24/30 |
| I2 | 8/10 | 8/10 | 8/10 | 24/30 |
| I3 | 8/10 | 8/10 | 8/10 | 24/30 |
| I4 | 8/10 | 8/10 | 8/10 | 24/30 |
| I5 | 4/5 | 4/5 | 4/5 | 12/15 |
| I6 | 8/10 | 8/10 | 8/10 | 24/30 |

Fonte: elaboração própria (2026).

Claude, DeepSeek, Gemini1 e Gemini2 tiveram os seis scripts funcionais de primeira. Nos 24 scripts funcionais, o enlace entre os pontos de acesso estava ativo, havia duas estações associadas a cada ponto de acesso e o teste entre todos os nós teve 12 respostas em 12 tentativas. Os seis scripts do GPT falharam na importação do módulo mininet.wifi, antes da abertura da CLI.

## Nível avançado

O nível avançado solicitou dois pontos de acesso, seis estações e mobilidade entre as áreas de cobertura. A Tabela 8 apresenta o atendimento por critério.

**Tabela 8. Atendimento aos critérios do nível avançado (atendidos / aplicáveis)**

| Critério | Rodada 1 | Rodada 2 | Rodada 3 | Total |
|---|---|---|---|---|
| A1 | 7/10 | 7/10 | 9/10 | 23/30 |
| A2 | 7/10 | 7/10 | 9/10 | 23/30 |
| A3 | 7/10 | 7/10 | 8/10 | 22/30 |
| A4 | 4/10 | 6/10 | 4/10 | 14/30 |
| A5 | 3/10 (+1 revisar) | 0/10 (+2 revisar) | 3/10 (+2 revisar) | 6/30 (+5 revisar) |
| A6 | 4/10 | 6/10 | 4/10 (+2 revisar) | 14/30 (+2 revisar) |

Fonte: elaboração própria (2026).

Dos 30 scripts, 23 abriram a CLI. O critério com menor atendimento foi A5, referente à troca de ponto de acesso, atendido em 6 scripts, com 5 itens marcados como “revisar”. O único script que atendeu a todos os critérios na execução do protocolo foi Gemini2-5, na primeira rodada. Os demais resultados foram agrupados em quatro situações:

a) sete scripts não abriram a CLI: GPT-5 e GPT-6 nas duas primeiras rodadas, DeepSeek-5 na primeira e DeepSeek-6 na segunda e na terceira;

b) nove scripts abriram a CLI, mas não apresentaram a associação inicial esperada: Claude-6 nas três rodadas, DeepSeek-6 e Gemini1-6 na primeira, e Gemini2-5, Gemini2-6, GPT-5 e GPT-6 na terceira;

c) dez scripts apresentaram a associação inicial correta, mas nenhuma troca de ponto de acesso: Claude-5 e Gemini1-5 nas três rodadas, Gemini1-6 na segunda e na terceira, e DeepSeek-5 na segunda e na terceira. Os dois scripts de DeepSeek-5 também não atenderam a A3;

d) três scripts do Gemini2 ficaram pendentes no critério A5: Gemini2-6 na primeira rodada e Gemini2-5 e Gemini2-6 na segunda.

### Perda de pacotes

A perda de pacotes foi medida por ping entre duas estações, preferencialmente móveis e em sentidos opostos, durante o período de deslocamento. Houve medição em 22 scripts. A Tabela 9 apresenta os valores.

**Tabela 9. Perda de pacotes nos scripts avançados (%)**

| Script | Rodada 1 | Rodada 2 | Rodada 3 |
|---|---|---|---|
| Claude-5 | 0,0 | 0,0 | 0,0 |
| Claude-6 | 50,0 | 100,0 | 48,0 |
| DeepSeek-5 | n. m. | n. m. | 0,0 |
| DeepSeek-6 | 100,0 | n. m. | n. m. |
| Gemini1-5 | 0,0 | 0,0 | 0,0 |
| Gemini1-6 | 29,0 | 0,0 | 0,0 |
| Gemini2-5 | 0,0 | 0,0 | 100,0 |
| Gemini2-6 | 0,0 | 0,0 | 100,0 |
| GPT-5 | n. m. | n. m. | 30,0 |
| GPT-6 | n. m. | n. m. | 44,0 |

Fonte: elaboração própria (2026). n. m.: não medido.

A perda foi de 0% em 13 scripts e variou de 29,0% a 100% nos outros nove. Os 13 scripts sem perda atenderam ao critério A4, e os nove com perda não o atenderam. A perda registrada coincidiu, portanto, com a falta de associação inicial das estações.

Entre os 13 scripts com perda de 0%, a troca de ponto de acesso foi observada em apenas um, Gemini2-5 na primeira rodada. O valor de 0% não deve ser interpretado, nos demais casos, como continuidade da comunicação durante a troca de ponto de acesso, pois essa troca não foi registrada.

## Tipos de erro e ajustes indicados

Cada falha foi classificada pelo primeiro critério não atendido. A Tabela 10 apresenta a distribuição das 42 falhas.

**Tabela 10. Tipos de erro por modelo**

| Modelo | Lógica | Alucinação | Sintaxe ou execução | Total |
|---|---|---|---|---|
| Claude | 6 | 0 | 0 | 6 |
| DeepSeek | 4 | 1 | 3 | 8 |
| Gemini1 | 6 | 0 | 0 | 6 |
| Gemini2 | 2 | 0 | 2 | 4 |
| GPT | 2 | 16 | 0 | 18 |
| Total | 20 | 17 | 5 | 42 |

Fonte: elaboração própria (2026).

Os erros de lógica corresponderam a 20 falhas (47,6%), das quais 19 no nível avançado. Nesses casos, o script foi executado, mas o resultado não correspondeu ao pedido. Os erros de alucinação corresponderam a 17 falhas (40,5%): 16 decorrentes da importação do módulo mininet.wifi pelo GPT e uma decorrente do uso de uma assinatura inexistente da função mobility pelo DeepSeek. Os erros de sintaxe ou de execução corresponderam a 5 falhas (11,9%).

O GPT repetiu a importação inválida em todos os scripts das duas primeiras rodadas e nos quatro primeiros da terceira. Em GPT-5 e GPT-6 da terceira rodada, a importação estava correta e a CLI foi aberta, mas os critérios A4 e A6 não foram atendidos.

**Tabela 11. Ajuste indicado para os scripts com falha**

| Modelo | Ajuste mínimo | Gerar novo código | Total |
|---|---|---|---|
| Claude | 0 | 6 | 6 |
| DeepSeek | 0 | 8 | 8 |
| Gemini1 | 0 | 6 | 6 |
| Gemini2 | 2 | 2 | 4 |
| GPT | 5 | 13 | 18 |
| Total | 7 | 35 | 42 |

Fonte: elaboração própria (2026).

O ajuste indicado é uma previsão baseada na leitura do código e dos registros de execução. Nenhum ajuste foi aplicado ou testado. Em 7 das 42 falhas (16,7%), a previsão foi de alteração em uma única linha. Nas outras 35 (83,3%), foi indicada a geração de novo código.

## Teste diagnóstico complementar

Nos três scripts pendentes do Gemini2, o processo responsável pela atualização das associações foi interrompido durante a medição de perda. O ping era executado no terminal da estação móvel, que o Mininet-WiFi também utiliza para desassociar a estação quando ela sai da área de cobertura. Por isso, não era possível determinar se a ausência de troca de ponto de acesso decorria do script ou da medição.

Para esclarecer essa questão, foi realizado um teste com cópias idênticas dos scripts, no qual o ping foi substituído por uma espera de mesma duração. O teste incluiu os três scripts pendentes e os oito em que A5 foi o único critério não atendido. Cada caso foi executado três vezes, em um total de 33 execuções. A Tabela 12 apresenta os resultados.

**Tabela 12. Resultados do teste diagnóstico sem o ping durante o deslocamento**

| Script | Rodada de origem | Execuções com troca de ponto de acesso | Perda no pingall (%) |
|---|---|---|---|
| Gemini2-6 | 1 | 3 de 3 | 0 |
| Gemini2-5 | 2 | 3 de 3 | 0 |
| Gemini2-6 | 2 | 3 de 3 | 0 |
| Claude-5 | 1 | 0 de 3 | 0 |
| Claude-5 | 2 | 0 de 3 | 0 |
| Claude-5 | 3 | 0 de 3 | 0 |
| Gemini1-5 | 1 | 0 de 3 | 0 |
| Gemini1-5 | 2 | 0 de 3 | 0 |
| Gemini1-5 | 3 | 0 de 3 | 0 |
| Gemini1-6 | 2 | 0 de 3 | 0 |
| Gemini1-6 | 3 | 0 de 3 | 0 |

Fonte: elaboração própria (2026).

Os três scripts do Gemini2 apresentaram troca de ponto de acesso nos dois sentidos nas nove execuções e atenderam a todos os critérios. Os oito scripts de Claude e Gemini1 não apresentaram troca em nenhuma das 24 execuções, o que manteve o veredito de falha. Os oito scripts sem troca utilizam o método de controle de associação ssf, enquanto os três scripts com troca não o utilizam. A relação causal entre esse parâmetro e o resultado não foi testada.

O teste diagnóstico não fazia parte do protocolo original. Por essa razão, seus resultados são apresentados separadamente. A Tabela 13 compara os totais do protocolo com os totais obtidos quando os três scripts pendentes são considerados funcionais de primeira.

**Tabela 13. Scripts funcionais de primeira antes e depois do teste diagnóstico**

| Modelo | Protocolo | Protocolo (%) | Com o diagnóstico | Com o diagnóstico (%) |
|---|---|---|---|---|
| Claude | 12 de 18 | 66,7 | 12 de 18 | 66,7 |
| DeepSeek | 10 de 18 | 55,6 | 10 de 18 | 55,6 |
| Gemini1 | 12 de 18 | 66,7 | 12 de 18 | 66,7 |
| Gemini2 | 11 de 18 | 61,1 | 14 de 18 | 77,8 |
| GPT | 0 de 18 | 0,0 | 0 de 18 | 0,0 |
| Total | 45 de 90 | 50,0 | 48 de 90 | 53,3 |

Fonte: elaboração própria (2026).

## Síntese dos resultados

Na aplicação do protocolo, Claude e Gemini1 tiveram a maior quantidade de scripts funcionais de primeira, com 12 de 18 cada. Com a incorporação do teste diagnóstico, Gemini2 passou a 14 de 18, seguido por Claude e Gemini1, com 12, DeepSeek, com 10, e GPT, sem scripts funcionais.

Claude e Gemini1 tiveram todos os scripts básicos e intermediários funcionais nas três rodadas, mas nenhum avançado. Gemini2 foi o único modelo com scripts avançados funcionais: um conforme o protocolo e quatro com o diagnóstico, todos nas duas primeiras rodadas. Na terceira rodada, porém, teve dois scripts funcionais de seis. DeepSeek falhou nos dois scripts básicos da primeira rodada e em todos os avançados. No GPT, 16 das 18 falhas tiveram a mesma causa.

Os resultados indicam que, para os modelos e pedidos avaliados, o nível de complexidade esteve associado a maior variação no resultado do que o tipo de pedido. A configuração da mobilidade e da troca de ponto de acesso concentrou as falhas de lógica.

## Limitações da avaliação

Os resultados devem ser considerados com as seguintes limitações:

a) cada script foi executado uma única vez no protocolo. Na terceira rodada, Claude-5 e Claude-6 tinham as mesmas posições iniciais e os mesmos pontos de acesso, mas associações iniciais diferentes, e a causa não foi identificada nos registros;

b) cada modelo teve 18 scripts avaliados e não foi aplicado teste de inferência estatística. Diferenças de um ou dois scripts entre modelos não são suficientes para afirmar superioridade;

c) a medição de perda interferiu na mobilidade em parte dos scripts do Gemini2. O teste diagnóstico tratou os casos em que A5 era o único critério pendente ou não atendido, mas não mediu a perda durante a troca de ponto de acesso;

d) a espera antes da primeira verificação e o formato dos comandos foram ajustados após um piloto na primeira rodada e mantidos nas rodadas seguintes;

e) os ajustes indicados são previsões e não foram verificados por execução;

f) a execução dos testes, a aplicação das regras e a organização dos dados tiveram apoio da ferramenta Claude Code, baseada em um modelo da mesma família de um dos modelos avaliados. Para reduzir esse risco, foram usados critérios definidos em protocolo e preservados os registros brutos de execução;

g) os resultados se referem às versões de software descritas neste capítulo e às respostas obtidas dos modelos no período da coleta.
