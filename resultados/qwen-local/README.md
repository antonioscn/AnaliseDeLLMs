# Qwen2.5-Coder 7B local (`mininet-qwen`)

Geração e avaliação de 18 códigos do Mininet-WiFi (6 prompts em 3 rodadas) com o Qwen2.5-Coder 7B, executado localmente no Ollama. O modelo recebe o contexto em português e 3 exemplos (few-shot) pelo Modelfile.

**Resultado:** 9 funcionais na primeira execução, 3 após ajuste mínimo e 6 falhas. Pareceres e decisões em `avaliacao_final_mininet-qwen.md`.

## Como reproduzir o modelo

Dentro desta pasta:

```bash
ollama pull qwen2.5-coder:7b
ollama create mininet-qwen -f Modelfile_v2_pt
ollama list
```

| Modelo | ID esperado |
|---|---|
| `mininet-qwen` | `722d0404ceda` |
| `qwen2.5-coder:7b` (base) | `dae161e27b0e` |

Se o ID da base for outro, a tag foi atualizada no Ollama e o ID do `mininet-qwen` também muda. Outra versão do Ollama também pode mudar o ID.

Parâmetros do Modelfile: `num_ctx 12288`, `num_predict 2048`, `top_p 0.9` e `repeat_penalty 1.05`. A `temperature` não é definida (vale o padrão). O modelo base é de 7,6 bilhões de parâmetros, com quantização Q4_K_M.

## Como gerar as respostas

```bash
python3 gerar.py 1          # rodada 1
python3 gerar_rodada.py 2   # rodada 2
python3 gerar_rodada.py 3   # rodada 3
```

- A seed é o número da rodada. Os 6 prompts são enviados em ordem, na mesma conversa.
- O `gerar.py` só começa se o `contexto.md` for igual ao SYSTEM do modelo.
- Na rodada 1, o prompt 1 foi gerado duas vezes com a mesma seed, e as respostas foram idênticas. Em outro hardware ou outra versão do Ollama, o texto pode mudar.

Os scripts `noite_rodada1.sh` e `noite_rodada.sh` fazem a geração e a avaliação completas, e os arquivos `.service` os executam pelo systemd. Eles usam os caminhos da VM original (`~/mininet-wifi/avaliacao/qwen` e o usuário `proj-mininet`) e precisam de Mininet-WiFi, `xvfb-run`, `sudo` sem senha e um `~/limpa.sh`, que não está nesta pasta e tem este conteúdo:

```bash
#!/bin/bash
sudo pkill -f 'hostapd.*mn[0-9]+_' ; sudo pkill -f 'wpa_supplicant.*mn[0-9]+_' ; sudo mn -c > /dev/null 2>&1 ; sudo modprobe -r mac80211_hwsim 2>/dev/null ; echo ">>> ambiente limpo"
```

## Ambiente usado

| Item | Valor |
|---|---|
| Ollama | 0.40.25 |
| Máquina | VM VMware |
| Processador | Intel Xeon E5620, 2,40 GHz, 2 vCPUs |
| Memória | 7,8 GiB de RAM e 4 GiB de swap |
| GPU | nenhuma (geração só na CPU) |
| Sistema | Ubuntu 22.04.5 LTS, kernel 5.15.0-208 |
| Python | 3.10.12 |
| Mininet-WiFi | 2.7 |

A geração é lenta neste hardware: o prompt 1 da rodada 1 levou cerca de 66 minutos.

## Conteúdo

| Caminho | O que é |
|---|---|
| `Modelfile_v2_pt`, `contexto.md`, `prompts/` | modelo, contexto e os 6 prompts |
| `gerar.py`, `gerar_rodada.py` | geração das respostas |
| `noite_rodada1.sh`, `noite_rodada.sh`, `*.service` | processo completo das rodadas |
| `respostas/rodadaN/` | respostas brutas, em JSON e Markdown |
| `codigos/rodadaN/` | os 18 códigos extraídos, sem alteração |
| `logs_geracao/` | andamento e status da geração |
| `avaliacao_rodadaN/logs/` | logs de execução no Mininet-WiFi |
| `ajuste/` | cópias com o ajuste mínimo, diffs e logs |
| `avaliacao_final_mininet-qwen.md` e `.csv` | parecer final dos 18 códigos |

A comparação com os modelos online está em `../consolidado/`.

## Limitação

O segundo exemplo do Modelfile (R2) tem um switch `s1` que não existe no `associationControl.py` original do Mininet-WiFi. Ele foi reproduzido em 5 dos 12 códigos intermediários e avançados, embora os prompts não o peçam.
