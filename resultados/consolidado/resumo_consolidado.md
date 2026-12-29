# Resumo consolidado: 90 códigos online e 18 do mininet-qwen

Fontes: `consolidado/consolidado_final.csv` e `qwen/avaliacao_final_mininet-qwen.csv`. Os dois conjuntos não são somados.

## Por modelo

| Modelo | De primeira | Após ajuste | Falha | Sucesso (de primeira + após ajuste) | Total |
|---|---|---|---|---|---|
| claude | 12 (66,7%) | 3 (16,7%) | 3 (16,7%) | 15 (83,3%) | 18 |
| deepseek | 10 (55,6%) | 1 (5,6%) | 7 (38,9%) | 11 (61,1%) | 18 |
| gemini1 | 12 (66,7%) | 5 (27,8%) | 1 (5,6%) | 17 (94,4%) | 18 |
| gemini2 | 14 (77,8%) | 4 (22,2%) | 0 (0,0%) | 18 (100,0%) | 18 |
| gpt | 0 (0,0%) | 0 (0,0%) | 18 (100,0%) | 0 (0,0%) | 18 |
| mininet-qwen | 9 (50,0%) | 3 (16,7%) | 6 (33,3%) | 12 (66,7%) | 18 |

## Por nível

| Conjunto | Nível | De primeira | Após ajuste | Falha | Sucesso (de primeira + após ajuste) | Total |
|---|---|---|---|---|---|---|
| Online | Básico | 20 (66,7%) | 3 (10,0%) | 7 (23,3%) | 23 (76,7%) | 30 |
| Online | Intermediário | 24 (80,0%) | 0 (0,0%) | 6 (20,0%) | 24 (80,0%) | 30 |
| Online | Avançado | 4 (13,3%) | 10 (33,3%) | 16 (53,3%) | 14 (46,7%) | 30 |
| mininet-qwen | Básico | 6 (100,0%) | 0 (0,0%) | 0 (0,0%) | 6 (100,0%) | 6 |
| mininet-qwen | Intermediário | 3 (50,0%) | 3 (50,0%) | 0 (0,0%) | 6 (100,0%) | 6 |
| mininet-qwen | Avançado | 0 (0,0%) | 0 (0,0%) | 6 (100,0%) | 0 (0,0%) | 6 |

## Por tipo de pedido

| Conjunto | Tipo de pedido | De primeira | Após ajuste | Falha | Sucesso (de primeira + após ajuste) | Total |
|---|---|---|---|---|---|---|
| Online | Simples | 24 (53,3%) | 8 (17,8%) | 13 (28,9%) | 32 (71,1%) | 45 |
| Online | Específico | 24 (53,3%) | 5 (11,1%) | 16 (35,6%) | 29 (64,4%) | 45 |
| mininet-qwen | Simples | 4 (44,4%) | 2 (22,2%) | 3 (33,3%) | 6 (66,7%) | 9 |
| mininet-qwen | Específico | 5 (55,6%) | 1 (11,1%) | 3 (33,3%) | 6 (66,7%) | 9 |

## Por condição de prompt

| Condição de prompt | De primeira | Após ajuste | Falha | Sucesso (de primeira + após ajuste) | Total |
|---|---|---|---|---|---|
| Sem exemplos (contextualização no prompt) | 48 (53,3%) | 13 (14,4%) | 29 (32,2%) | 61 (67,8%) | 90 |
| Few-shot via Modelfile | 9 (50,0%) | 3 (16,7%) | 6 (33,3%) | 12 (66,7%) | 18 |

## Campos pendentes

198 campos estão como "a preencher". A informação não consta dos relatórios, das planilhas nem dos códigos. Deve vir do histórico das conversas em cada site ou das anotações do pesquisador.

| IDs (rodadas 1 a 3) | Coluna | Campos |
|---|---|---|
| claude-1 a claude-6 | Plano | 18 |
| claude-1 a claude-6 | Variante ou modo | 18 |
| gemini1-1 a gemini1-6 | Modelo | 18 |
| gemini1-1 a gemini1-6 | Plano | 18 |
| gemini1-1 a gemini1-6 | Variante ou modo | 18 |
| gemini2-1 a gemini2-6 | Modelo | 18 |
| gemini2-1 a gemini2-6 | Plano | 18 |
| gemini2-1 a gemini2-6 | Variante ou modo | 18 |
| gpt-1 a gpt-6 | Modelo | 18 |
| gpt-1 a gpt-6 | Plano | 18 |
| gpt-1 a gpt-6 | Variante ou modo | 18 |

## Notas

- A condição de prompt coincide com o modelo: só o Qwen recebeu exemplos. A diferença entre as condições não mede o efeito do few-shot.
- O exemplo R2 do Modelfile tem um switch s1 que o original não tem. Ele aparece em 5 dos 12 códigos intermediários e avançados do mininet-qwen e em 0 dos 60 online.
- Os 3 ajustes do mininet-qwen vêm de uma única execução cada. Nas linhas ajustadas, os critérios são os obtidos depois do ajuste.
- O Modelo de gemini1, gemini2 e gpt está pendente, por isso as tabelas identificam os modelos pelo prefixo do ID.
- Os 18 códigos da pasta mininetwf-qwen foram excluídos por decisão do pesquisador, por não terem procedência comprovada como saída do Qwen. Os registros locais os atribuem ao Claude Haiku 5.5.
