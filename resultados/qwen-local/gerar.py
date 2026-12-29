#!/usr/bin/env python3
"""Gera as respostas do modelo mininet-qwen para uma rodada.

Uso:
    python3 gerar.py N            # rodada completa: prompts 1..6
    python3 gerar.py N --teste    # teste: só o prompt 1, em respostas/teste

O contexto vem do SYSTEM do modelo; antes de gerar, o script confere que ele é
igual ao contexto.md. O andamento é anexado a progresso.log.

Uma única conversa (histórico começa vazio) é usada em toda a rodada.

Em erro HTTP, de conexão ou de tempo esgotado, a MESMA chamada (mesmo histórico)
é repetida até 3 vezes, com 60 s de espera. Se o Ollama não responder depois da
espera, o serviço dele é reiniciado. Se a falha persistir, o prompt sai do
histórico, fica registrado em qwen-P.falha e a rodada segue para o próximo.
Saída: 0 = todas as respostas; 2 = alguma falhou.
"""
import argparse
import http.client
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

URL = "http://localhost:11434/api/chat"
MODELO = "mininet-qwen"
BASE = Path(__file__).resolve().parent
URL_VERSAO = "http://localhost:11434/api/version"
NOVAS_TENTATIVAS = 3
ESPERA_S = 60
# Limite por chamada. É alto de propósito: nesta VM (~0,7 token/s de leitura e
# ~0,45 de geração), reler a conversa inteira depois de um reinício leva horas.
LIMITE_S = 8 * 3600
# HTTPError, URLError, ConnectionError e TimeoutError são subclasses de OSError.
ERROS = (OSError, http.client.HTTPException)


def chamar(historico, seed):
    """Envia o histórico à API e devolve (resposta bruta, duração em segundos)."""
    corpo = json.dumps({
        "model": MODELO,
        "messages": historico,
        "stream": False,
        "keep_alive": -1,  # mantém o modelo carregado entre as chamadas
        "options": {"seed": seed},
    }).encode("utf-8")
    req = urllib.request.Request(URL, data=corpo, headers={"Content-Type": "application/json"})
    inicio = time.perf_counter()
    with urllib.request.urlopen(req, timeout=LIMITE_S) as r:
        bruto = json.load(r)
    return bruto, time.perf_counter() - inicio


def salvar_json(caminho, bruto, duracao):
    """Salva a resposta bruta, acrescentando duração e eval_count."""
    dados = dict(bruto)
    dados["duracao_s"] = round(duracao, 3)
    dados["eval_count"] = bruto.get("eval_count")
    caminho.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")


def registrar(msg):
    """Mostra a mensagem e a anexa ao progresso.log, com data e hora."""
    linha = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}"
    print(linha, flush=True)
    with open(BASE / "progresso.log", "a", encoding="utf-8") as f:
        f.write(linha + "\n")


def gravar_status(situacao, descricao):
    """Anexa um evento ao status.txt: HORÁRIO | OK ou ERRO | descrição."""
    descricao = " ".join(descricao.split())
    with open(BASE / "status.txt", "a", encoding="utf-8") as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} | {situacao} | {descricao}\n")


def ollama_responde():
    """Diz se a API do Ollama responde."""
    try:
        with urllib.request.urlopen(URL_VERSAO, timeout=30) as r:
            return r.status == 200
    except ERROS:
        return False


def reiniciar_ollama():
    """Reinicia o serviço do Ollama e espera até 2 min pela API."""
    # ignore-dependencies: sem isso, o systemd reiniciaria também o
    # qwen-noite.service (Requires=ollama.service) e mataria este script.
    p = subprocess.run(["sudo", "-n", "systemctl", "restart",
                        "--job-mode=ignore-dependencies", "ollama"],
                       capture_output=True, text=True)
    if p.returncode != 0:
        registrar(f"reinício do ollama falhou: {p.stderr.strip()}")
    for _ in range(24):
        if ollama_responde():
            registrar("ollama respondeu depois do reinício")
            return
        time.sleep(5)
    registrar("ollama não respondeu em 2 min depois do reinício")


def chamar_com_retentativa(p, historico, seed):
    """Chama a API e repete a mesma chamada em caso de erro (até NOVAS_TENTATIVAS)."""
    for tentativa in range(NOVAS_TENTATIVAS + 1):
        try:
            return chamar(historico, seed)
        except ERROS as e:
            detalhe = f"{type(e).__name__}: {e}"
            if isinstance(e, urllib.error.HTTPError):
                try:
                    detalhe += " " + e.read(300).decode("utf-8", "replace").strip()
                except ERROS:
                    pass
            registrar(f"prompt {p}: ERRO na chamada {tentativa + 1}: {detalhe}")
            gravar_status("ERRO", f"código {p}: erro na chamada {tentativa + 1}: {detalhe}")
            if tentativa == NOVAS_TENTATIVAS:
                registrar(f"prompt {p}: desisto depois de {NOVAS_TENTATIVAS} novas tentativas")
                raise
        time.sleep(ESPERA_S)
        if not ollama_responde():
            registrar("ollama não responde: reiniciando o serviço")
            reiniciar_ollama()
        registrar(f"prompt {p}: nova tentativa {tentativa + 1} de {NOVAS_TENTATIVAS} "
                  "(mesmo histórico)")
        gravar_status("ERRO", f"código {p}: nova tentativa {tentativa + 1} de {NOVAS_TENTATIVAS}")


def conferir_system():
    """Para com erro se o SYSTEM do modelo diferir do contexto.md."""
    modelfile = subprocess.run(["ollama", "show", MODELO, "--modelfile"],
                               capture_output=True, text=True, check=True).stdout
    achado = re.search(r'^SYSTEM (?:"""(.*?)"""|([^\n]*))', modelfile, re.M | re.S)
    system = (achado.group(1) or achado.group(2) or "").strip() if achado else ""
    contexto = (BASE / "contexto.md").read_text(encoding="utf-8").strip()
    if system != contexto:
        sys.exit(f"ERRO: o SYSTEM de {MODELO} é diferente do contexto.md; nada foi gerado.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("rodada", type=int, help="número da rodada (também é a seed)")
    ap.add_argument("--teste", action="store_true",
                    help="só o prompt 1, salvando em respostas/teste")
    args = ap.parse_args()

    conferir_system()

    pasta = BASE / "respostas" / ("teste" if args.teste else f"rodada{args.rodada}")
    pasta.mkdir(parents=True, exist_ok=True)
    prompts = [1] if args.teste else [1, 2, 3, 4, 5, 6]

    # conversa nova e vazia: o contexto agora vem do SYSTEM do modelo
    historico = []
    registrar(f"rodada {args.rodada}{' (teste)' if args.teste else ''}: início, seed={args.rodada}")

    falhas = []
    # prompts em ordem, na mesma conversa
    for p in prompts:
        texto = (BASE / "prompts" / f"{p}.txt").read_text(encoding="utf-8").strip()
        historico.append({"role": "user", "content": texto})
        registrar(f"prompt {p}: enviado")
        try:
            bruto, dur = chamar_com_retentativa(p, historico, args.rodada)
        except ERROS as e:
            historico.pop()  # sem resposta, o prompt não pode ficar na conversa
            falhas.append(p)
            (pasta / f"qwen-{p}.falha").write_text(f"{type(e).__name__}: {e}\n", encoding="utf-8")
            registrar(f"prompt {p}: falha persistente, sigo para o próximo prompt")
            gravar_status("ERRO", f"código {p} não gerado: falha persistente, segue para o próximo")
            continue
        resposta = bruto["message"]["content"]
        historico.append({"role": "assistant", "content": resposta})
        salvar_json(pasta / f"qwen-{p}.json", bruto, dur)
        (pasta / f"qwen-{p}.md").write_text(resposta, encoding="utf-8")
        registrar(f"prompt {p}: {dur:.1f}s, eval_count={bruto.get('eval_count')}, "
                  f"done_reason={bruto.get('done_reason')}")
        gravar_status("OK", f"código {p} gerado ({bruto.get('eval_count')} tokens, "
                            f"{dur / 60:.1f} min){' (teste)' if args.teste else ''}")

    registrar(f"salvo em {pasta}" + (f", sem resposta nos prompts {falhas}" if falhas else ""))
    return 2 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
