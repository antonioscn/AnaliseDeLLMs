# Resumo consolidado das 3 rodadas

Modelos identificados pelo prefixo do arquivo.

## Vereditos por modelo

| Modelo | Funcional na primeira execução | Funcional após ajuste mínimo | Falha | Total |
|---|---|---|---|---|
| claude | 12 | 3 | 3 | 18 |
| deepseek | 10 | 1 | 7 | 18 |
| gemini1 | 12 | 5 | 1 | 18 |
| gemini2 | 14 | 4 | 0 | 18 |
| gpt | 0 | 0 | 18 | 18 |
| Total | 48 | 13 | 29 | 90 |

## Vereditos por nível

| Nível | Funcional na primeira execução | Funcional após ajuste mínimo | Falha | Total |
|---|---|---|---|---|
| Básico | 20 | 3 | 7 | 30 |
| Intermediário | 24 | 0 | 6 | 30 |
| Avançado | 4 | 10 | 16 | 30 |
| Total | 48 | 13 | 29 | 90 |

## Vereditos por tipo de pedido

| Tipo de pedido | Funcional na primeira execução | Funcional após ajuste mínimo | Falha | Total |
|---|---|---|---|---|
| Simples | 24 | 8 | 13 | 45 |
| Específico | 24 | 5 | 16 | 45 |
| Total | 48 | 13 | 29 | 90 |

## Vereditos por rodada

| Rodada | Funcional na primeira execução | Funcional após ajuste mínimo | Falha | Total |
|---|---|---|---|---|
| 1 | 16 | 3 | 11 | 30 |
| 2 | 18 | 3 | 9 | 30 |
| 3 | 14 | 7 | 9 | 30 |
| Total | 48 | 13 | 29 | 90 |

## Taxa de sucesso por modelo e nível (primeira execução + após ajuste)

| Modelo | Básico | Intermediário | Avançado | Total |
|---|---|---|---|---|
| claude | 100,0% (6/6) | 100,0% (6/6) | 50,0% (3/6) | 83,3% (15/18) |
| deepseek | 83,3% (5/6) | 100,0% (6/6) | 0,0% (0/6) | 61,1% (11/18) |
| gemini1 | 100,0% (6/6) | 100,0% (6/6) | 83,3% (5/6) | 94,4% (17/18) |
| gemini2 | 100,0% (6/6) | 100,0% (6/6) | 100,0% (6/6) | 100,0% (18/18) |
| gpt | 0,0% (0/6) | 0,0% (0/6) | 0,0% (0/6) | 0,0% (0/18) |
| Total | 76,7% (23/30) | 80,0% (24/30) | 46,7% (14/30) | 67,8% (61/90) |

## Checagem de consistência

| Item | Resultado |
|---|---|
| 90 linhas | OK (90) |
| 30 scripts em cada rodada, sem repetição | OK |
| Nenhum valor fora das listas permitidas | OK |
| Nenhum "revisar" restante | OK |
| Perda preenchida só no avançado | OK |
| Critérios, veredito, ajuste e tipo de erro coerentes entre si | OK |
| Linha de exemplo do pedido reproduzida | OK |
| Modelo, plano e variante preenchidos | PENDENTE ("?" em claude, gemini1, gemini2, gpt) |
