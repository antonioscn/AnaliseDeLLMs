#!/usr/bin/env python3
"""Roda o gerar.py, sem alterá-lo, com os registros separados por rodada.

Uso: python3 gerar_rodada.py N

A geração é toda do gerar.py. Aqui só mudam os nomes de dois arquivos:
    progresso.log -> progresso_rodadaN.log
    status.txt    -> status_rodadaN.txt
"""
import sys
import time

sys.dont_write_bytecode = True
import gerar

if len(sys.argv) != 2 or not sys.argv[1].isdecimal() or int(sys.argv[1]) < 2:
    sys.exit("uso: gerar_rodada.py N (N >= 2; a rodada 1 já terminou)")
N = int(sys.argv[1])


def registrar(msg):
    linha = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}"
    print(linha, flush=True)
    with open(gerar.BASE / f"progresso_rodada{N}.log", "a", encoding="utf-8") as f:
        f.write(linha + "\n")


def gravar_status(situacao, descricao):
    descricao = " ".join(descricao.split())
    with open(gerar.BASE / f"status_rodada{N}.txt", "a", encoding="utf-8") as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} | {situacao} | {descricao}\n")


gerar.registrar = registrar
gerar.gravar_status = gravar_status
sys.exit(gerar.main())
