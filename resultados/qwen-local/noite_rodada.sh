#!/bin/bash
# Processo noturno de uma rodada do mininet-qwen (a partir da 2).
#   Fase 1: geração (gerar.py N).   Fase 2: extração, execução e CSV preliminar.
# Pode ser reiniciado a qualquer momento: o estado é lido dos arquivos.
# Uso: noite_rodada.sh N          processo completo da rodada N (é o que o serviço chama)
#      noite_rodada.sh aux ...    funções auxiliares em Python (fim do arquivo)
# Saída: 0 = terminou; 1 = falhou, o systemd tenta de novo; 3 = erro que não
# adianta repetir (modelo trocado ou outro processo em uso).
set -u -o pipefail
export LC_ALL=C.UTF-8

EU=$(readlink -f "$0")
RAIZ=${NOITE_RAIZ:-$HOME/mininet-wifi/avaliacao/qwen}
MODELO=mininet-qwen
ID_ESPERADO=722d0404ceda
NR=${1:-}   # número da rodada, que também é a seed
RODADA=$RAIZ/respostas/rodada$NR
CODIGOS=$RAIZ/codigos/rodada$NR
AVAL=$RAIZ/avaliacao_rodada$NR
LOG=$RAIZ/noite_rodada$NR.log
STATUS=$RAIZ/status_rodada$NR.txt
LIMPA=$HOME/limpa.sh
SERVICO=qwen-noite@$NR.service
LIMITE=300

aux() {   # roda o Python embutido no fim deste arquivo
    python3 -c "$(sed '1,/^#### PYTHON ####$/d; /^FIM_PYTHON$/d' "$EU")" "$@"
}
if [ "${1:-}" = aux ]; then shift; aux "$@"; exit; fi
# a rodada 1 já terminou e não pode ser tocada
if ! [[ $NR =~ ^[1-9][0-9]*$ ]] || [ "$NR" = 1 ]; then
    echo "uso: noite_rodada.sh N (N >= 2)" >&2; exit 3
fi

log()   { echo "$(date '+%Y-%m-%d %H:%M:%S') $*" | tee -a "$LOG"; }
status() { echo "$(date '+%Y-%m-%d %H:%M:%S') | $1 | $2" >>"$STATUS"; }
falha() { log "ERRO: $*"; status ERRO "$*"; exit 1; }
fatal() { log "ERRO sem repetição automática: $*"; status ERRO "$* (sem repetição automática)"; exit 3; }

cd "$RAIZ" || exit 3
exec 9<"$EU"; flock -n 9 || fatal "já existe outro noite_rodada.sh rodando"
trap 'log "INTERROMPIDO por sinal (parada do serviço ou desligamento)"; status ERRO "processo interrompido por sinal"; exit 143' TERM INT

parar_parcial() {
    fatal "geração terminou com falha persistente em algum prompt (veja *.falha); respostas mantidas, fase 2 não iniciada porque exige as 6"
}

# ---------------------------------------------------------------- fase 1
fase1() {
    log "FASE 1 (geração): início"
    pgrep -f '^python3 .*gerar(_rodada)?\.py' >/dev/null && falha "gerar.py já está rodando"

    local i id destino d rc
    for i in $(seq 60); do
        curl -sf -m 10 http://localhost:11434/api/version >/dev/null && break
        [ "$i" = 60 ] && falha "o Ollama não respondeu em 5 min"
        sleep 5
    done
    id=$(ollama list | awk -v m="$MODELO:latest" '$1==m{print $2}')
    [ "$id" = "$ID_ESPERADO" ] || fatal "ID do modelo é '$id', esperado $ID_ESPERADO"

    if [ -e "$RODADA" ]; then
        destino=$RAIZ/respostas/rodada${NR}_interrompida_$(date +%Y%m%d_%H%M%S)
        status ERRO "geração incompleta, recomeça do zero (códigos 1 a 6)"
        mv -nT "$RODADA" "$destino" || falha "não consegui renomear $RODADA"
        log "rodada incompleta renomeada para $(basename "$destino")"
    fi
    # sobras de fase 2 de outra geração não podem ser misturadas com esta
    for d in "$CODIGOS" "$AVAL"; do
        [ -e "$d" ] || continue
        mv -nT "$d" "${d}_antigo_$(date +%Y%m%d_%H%M%S)" || falha "não consegui renomear $d"
        log "pasta antiga renomeada: $d"
    done

    log "gerar.py $NR: início"
    python3 gerar_rodada.py "$NR" >>"$LOG" 2>&1 &
    wait $!; rc=$?
    # com falha persistente em algum prompt, não refaz do zero nem segue para a fase 2
    [ "$rc" = 2 ] && aux parcial "$RODADA" && parar_parcial
    [ "$rc" = 0 ] || falha "gerar.py terminou com erro (veja progresso_rodada$NR.log)"
    log "gerar.py $NR: fim"
    aux completa "$RODADA" || falha "gerar.py terminou, mas faltam respostas"
    log "FASE 1 (geração): fim, 6 respostas"
}

# ---------------------------------------------------------------- fase 2
limpar() { "$LIMPA" >/dev/null 2>&1 9<&-; }

executar() {   # $1 = nome (qwen-P). O log só ganha o nome final ao terminar.
    local n=$1 t0 rc
    limpar
    t0=$(date +%s)
    # timeout por dentro do sudo: assim ele consegue encerrar o grupo todo (root)
    # em pasta própria: o net.stop() apaga *.apconf da pasta atual, e em $RAIZ há
    # dois da rodada 1
    ( cd "$AVAL/execucao" && exec sudo -n timeout -k 20 "$LIMITE" xvfb-run -a python3 "$CODIGOS/$n.py" \
        <"$AVAL/comandos/$n.txt" >"$AVAL/logs/$n.log.parcial" 2>&1 9<&- ) &
    wait $!; rc=$?
    limpar
    echo "rc=$rc duracao=$(( $(date +%s) - t0 ))" >"$AVAL/logs/$n.rc"
    mv -f "$AVAL/logs/$n.log.parcial" "$AVAL/logs/$n.log"
    log "$n: execução terminou, $(cat "$AVAL/logs/$n.rc")"
}

fase2() {
    log "FASE 2 (execução): início"
    local i p n livre veredito
    sudo -n true || falha "sudo pediu senha"
    command -v xvfb-run >/dev/null || fatal "xvfb-run não encontrado"
    [ -x "$LIMPA" ] || fatal "$LIMPA não existe ou não é executável"
    pgrep -f '^bash .*mininet:' >/dev/null && falha "há um Mininet-WiFi rodando"

    log "descarregar o modelo: início"
    ollama stop "$MODELO" >/dev/null 2>&1
    for i in $(seq 24); do
        [ -z "$(ollama ps | awk 'NR>1')" ] && break
        [ "$i" = 24 ] && falha "o modelo continua carregado depois de 2 min"
        sleep 5
    done
    livre=$(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo)
    log "descarregar o modelo: fim, ${livre} MiB disponíveis"
    [ "$livre" -ge 3000 ] || falha "memória disponível abaixo de 3000 MiB"
    status OK "modelo descarregado (${livre} MiB disponíveis)"

    mkdir -p "$CODIGOS" "$AVAL/logs" "$AVAL/comandos" "$AVAL/execucao"
    local novos=""   # numa retomada, não repete no status o que já foi extraído
    for p in 1 2 3 4 5 6; do
        [ -f "$CODIGOS/qwen-$p.py" ] || [ -f "$CODIGOS/qwen-$p.txt" ] || novos+=" $p"
    done
    log "extração dos códigos: início"
    aux extrair "$RODADA" "$CODIGOS" 2>&1 | tee -a "$LOG" || falha "extração falhou"
    log "extração dos códigos: fim"
    for p in $novos; do
        if [ -f "$CODIGOS/qwen-$p.py" ]; then status OK "código $p extraído"
        else status ERRO "código $p não extraído: resposta sem código completo"; fi
    done

    log "py_compile (só registro): início"
    : >"$AVAL/py_compile.txt"
    for p in 1 2 3 4 5 6; do
        n=qwen-$p
        [ -f "$CODIGOS/$n.py" ] || { echo "$n: sem código" >>"$AVAL/py_compile.txt"; continue; }
        if PYTHONPYCACHEPREFIX=/tmp/qwen_noite_pyc python3 -m py_compile "$CODIGOS/$n.py" \
            2>"$AVAL/py_compile.tmp"; then
            echo "$n: ok" >>"$AVAL/py_compile.txt"
        else
            { echo "$n: ERRO"; cat "$AVAL/py_compile.tmp"; } >>"$AVAL/py_compile.txt"
        fi
    done
    rm -f "$AVAL/py_compile.tmp"
    log "py_compile: fim ($(grep -E '^qwen-' "$AVAL/py_compile.txt" | paste -sd' '))"

    for p in 1 2 3 4 5 6; do
        n=qwen-$p
        if [ ! -f "$CODIGOS/$n.py" ]; then log "$n: resposta sem código, não executa"; continue; fi
        if [ -f "$AVAL/logs/$n.log" ]; then log "$n: log completo já existe, pulo"; continue; fi
        aux comandos "$p" "$CODIGOS/$n.py" "$AVAL/comandos/$n.txt" 2>&1 | tee -a "$LOG" \
            || falha "não consegui criar os comandos de $n"
        log "$n: execução, início"
        executar "$n"
        if ! aux contaminado "$CODIGOS/$n.py" "$AVAL/logs/$n.log"; then
            log "$n: SSID estranho no log (contaminação), refaço uma vez"
            status ERRO "código $p: contaminação no log, nova tentativa de execução"
            mv -f "$AVAL/logs/$n.log" "$AVAL/logs/$n.contaminado.log"
            executar "$n"
        fi
        # mesma avaliação do CSV final, só para ler o veredito deste código
        veredito=$(aux avaliar "$CODIGOS" "$AVAL/logs" "/tmp/qwen_noite_status_rodada$NR.csv" qwen "$MODELO" \
            2>/dev/null | sed -n "s/^  $n: \(.*\) (.*)\$/\1/p")
        status OK "código $p executado (${veredito:-veredito não calculado})"
    done

    log "resultados preliminares: início"
    aux avaliar "$CODIGOS" "$AVAL/logs" "$AVAL/resultados_preliminares.csv" qwen "$MODELO" \
        2>&1 | tee -a "$LOG" || falha "a avaliação automática falhou"
    log "resultados preliminares: fim, $AVAL/resultados_preliminares.csv"
    log "FASE 2 (execução): fim"
}

log "==== noite_rodada.sh $NR: início (pid $$)"
if aux completa "$RODADA"; then
    log "fase 1 já está completa, pulo para a fase 2"
elif aux parcial "$RODADA"; then
    parar_parcial
else
    fase1
fi
fase2
sudo -n systemctl disable "$SERVICO" >/dev/null 2>&1 \
    && log "serviço $SERVICO desativado" || log "AVISO: não consegui desativar $SERVICO"
log "==== noite_rodada.sh $NR: fim, tudo terminou"
status OK "processo concluído, resultados_preliminares.csv gravado"
exit 0

: <<'FIM_PYTHON'
#### PYTHON ####
import ast, csv, json, re, sys
from pathlib import Path

NUM = {1: ("básico", "simples"), 2: ("básico", "específico"),
       3: ("intermediário", "simples"), 4: ("intermediário", "específico"),
       5: ("avançado", "simples"), 6: ("avançado", "específico")}
SIM, NAO, NA, REV = "atendido", "não atendido", "não se aplica", "revisar"
ASSOC = ("py [(s.name, s.cmd('iw dev {0}-wlan0 link > /tmp/{0}.l; grep -e Connected -e SSID "
         "/tmp/{0}.l'.format(s.name)).strip()) for s in net.stations]")
T0 = "/tmp/qwen_noite_t0"


# ------------------------------------------------ fase 1: rodada completa?
def completa(pasta):
    for p in range(1, 7):
        try:
            d = json.loads((Path(pasta) / f"qwen-{p}.json").read_text(encoding="utf-8"))
            md = (Path(pasta) / f"qwen-{p}.md").read_text(encoding="utf-8")
        except (OSError, ValueError):
            return False
        if not d.get("done") or d["message"]["content"] != md:
            return False
    return True


def parcial(pasta):
    """Todos os prompts foram tentados, com ao menos uma resposta e uma falha."""
    tem = lambda p, ext: (Path(pasta) / f"qwen-{p}.{ext}").exists()
    ok = [tem(p, "json") and tem(p, "md") for p in range(1, 7)]
    falha = [tem(p, "falha") for p in range(1, 7)]
    return any(ok) and any(falha) and all(a or b for a, b in zip(ok, falha))


# ------------------------------------------------ extração do código
def blocos(texto):
    """Blocos cercados por ``` : lista de (linguagem, código, fechado)."""
    saida, atual, ling = [], None, ""
    for linha in texto.splitlines(keepends=True):
        if atual is None:
            m = re.match(r"\s*```\s*(\w*)", linha)
            if m:
                atual, ling = [], m.group(1).lower()
        elif re.match(r"\s*```\s*$", linha):
            saida.append((ling, "".join(atual), True))
            atual = None
        else:
            atual.append(linha)
    if atual is not None:
        saida.append((ling, "".join(atual), False))
    return saida


def extrair(origem, destino):
    for p in range(1, 7):
        texto = (Path(origem) / f"qwen-{p}.md").read_text(encoding="utf-8")
        py = [b for b in blocos(texto) if b[0] in ("python", "python3", "py")
              or (b[0] == "" and "import " in b[1])]
        bons = [b[1] for b in py if b[2] and "import " in b[1]]
        base = Path(destino) / f"qwen-{p}"
        nota = ""
        if bons:
            codigo = max(bons, key=len)
            if len(py) > 1:
                nota = f" ({len(py)} blocos Python na resposta, usado o maior completo)"
            base.with_suffix(".py").write_bytes(codigo.encode("utf-8"))
            print(f"  qwen-{p}.py: {len(codigo.splitlines())} linhas{nota}")
        else:
            base.with_suffix(".txt").write_bytes(texto.encode("utf-8"))
            print(f"  qwen-{p}.txt: resposta sem código completo")


# ------------------------------------------------ leitura do script gerado
class Codigo:
    """Dados tirados do script por inspeção, sem executá-lo."""

    def __init__(self, caminho):
        self.texto = Path(caminho).read_text(encoding="utf-8")
        self.nome_arq = Path(caminho).name
        self.chamadas, self.consts, self.var, self.tipo = [], {}, {}, {}
        self.pos, self.ssid_dinamico = {}, False
        try:
            arvore = ast.parse(self.texto)
        except (SyntaxError, ValueError):
            self.ok = False
            self.strings = set(re.findall(r"""['"]([^'"\n]*)['"]""", self.texto))
            return
        self.ok = True
        nos = list(ast.walk(arvore))
        self.strings = {n.value for n in nos
                        if isinstance(n, ast.Constant) and isinstance(n.value, str)}
        for n in nos:
            if isinstance(n, ast.Assign) and len(n.targets) == 1 \
                    and isinstance(n.targets[0], ast.Name):
                try:
                    self.consts[n.targets[0].id] = ast.literal_eval(n.value)
                except (ValueError, TypeError, SyntaxError, MemoryError):
                    pass
                if isinstance(n.value, ast.Call):
                    self._no(n.value, n.targets[0].id)
            if isinstance(n, ast.Call):
                self.chamadas.append(n)
                if isinstance(n.func, ast.Attribute) and n.func.attr.startswith("add"):
                    self._no(n, None)
        self.chamadas.sort(key=lambda c: (c.lineno, c.col_offset))

    def valor(self, no):
        if isinstance(no, ast.Name):
            return self.consts.get(no.id)
        try:
            return ast.literal_eval(no)
        except (ValueError, TypeError, SyntaxError):
            return None

    @staticmethod
    def fn(c):
        return c.func.attr if isinstance(c.func, ast.Attribute) else getattr(c.func, "id", "")

    @staticmethod
    def dono(c):
        v = getattr(c.func, "value", None)
        return v.id if isinstance(v, ast.Name) else ""

    def kw(self, c, nome):
        for k in c.keywords:
            if k.arg == nome:
                return self.valor(k.value)
        return None

    def _no(self, c, variavel):
        f = self.fn(c)
        if f == "Mininet_wifi" and variavel:
            self.tipo[variavel] = "net"
            return
        t = {"addStation": "sta", "addAccessPoint": "ap", "addController": "c"}.get(f)
        if not t:
            return
        nome = self.valor(c.args[0]) if c.args else self.kw(c, "name")
        if any(k.arg == "ssid" and not isinstance(k.value, ast.Constant) for k in c.keywords):
            self.ssid_dinamico = True
        if isinstance(nome, str):
            self.tipo[nome] = t
            xyz = coord(self.kw(c, "position"))
            if xyz:
                self.pos[nome] = xyz
            if variavel:
                self.var[variavel] = nome

    def nomes(self, t):
        return sorted(n for n, x in self.tipo.items() if x == t)

    def linhas(self, *funcoes):
        if self.ok:
            return [c.lineno for c in self.chamadas if self.fn(c) in funcoes]
        return [i for i, l in enumerate(self.texto.splitlines(), 1)
                if re.search(r"\b(%s)\(" % "|".join(funcoes), l.split("#")[0])]

    def mobilidade(self):
        """{estação: dict(ini, fim, t0, t1)} lido das chamadas mobility()."""
        m = {}
        for c in self.chamadas:
            if self.fn(c) != "mobility" or len(c.args) < 2:
                continue
            a = c.args[0]
            nome = self.var.get(a.id) if isinstance(a, ast.Name) else self.valor(a)
            fase, t = self.valor(c.args[1]), self.kw(c, "time")
            if not isinstance(nome, str) or fase not in ("start", "stop"):
                continue
            d = m.setdefault(nome, {})
            xyz = coord(self.kw(c, "position"))
            if fase == "start":
                d["ini"], d["t0"] = xyz or self.pos.get(nome), t
            else:
                d["fim"], d["t1"] = xyz, t
        return m

    def tempo_stop(self):
        """(instante do fim da mobilidade, de onde veio)."""
        num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
        ts = [self.kw(c, "time") for c in self.chamadas if self.fn(c) == "stopMobility"]
        ts = [t for t in ts if num(t)]
        if ts:
            return max(ts), "stopMobility"
        ts = [d.get("t1") for d in self.mobilidade().values()]
        ts = [t for t in ts if num(t)]
        if ts:
            return max(ts), "última parada de mobility (stopMobility sem tempo legível)"
        return None, "sem mobilidade com tempo legível no código"

    def ap_previsto(self, xyz):
        aps = [(sum((a - b) ** 2 for a, b in zip(xyz, self.pos[n])), n)
               for n in self.nomes("ap") if n in self.pos] if xyz else []
        return min(aps)[1] if len(aps) == 2 else None


def coord(v):
    try:
        xyz = [float(x) for x in (v.split(",") if isinstance(v, str) else v)]
        return xyz if len(xyz) >= 2 else None
    except (TypeError, ValueError):
        return None


# ------------------------------------------------ arquivo de comandos
def comandos(p, py, saida):
    p, cod = int(p), Codigo(py)

    def dois(t, padrao):
        n = cod.nomes(t)
        return n if len(n) >= len(padrao) else padrao
    s, a = dois("sta", ["sta1", "sta2"]), dois("ap", ["ap1"] if p < 3 else ["ap1", "ap2"])
    eco = lambda x: f'sh echo "=== {x} ==="'
    info = lambda ap: f"py {ap}.cmd('iw dev {ap}-wlan1 info')"
    if p <= 2:
        l = ["sh sleep 10", eco("B2"), "nodes", eco("B3"),
             f"py {s[0]}.cmd('iw dev {s[0]}-wlan0 link')",
             f"py {s[1]}.cmd('iw dev {s[1]}-wlan0 link')", eco("B4"), info(a[0]),
             eco("B6"), f"py {s[0]}.cmd('ping -c 5 ' + {s[1]}.IP())"]
    elif p <= 4:
        l = ["sh sleep 10", eco("I2"), "nodes", eco("I3"), "links", eco("I4"), ASSOC,
             eco("I5"), info(a[0]), info(a[1]), eco("I6"), "pingall"]
    else:
        fim, origem = cod.tempo_stop()
        l = [f"sh date +%s > {T0}", "sh sleep 6", eco("A4"), ASSOC, eco("A2"), "nodes",
             "links", info(a[0]), info(a[1])]
        if fim is None:
            print(f"  qwen-{p}: sem espera de mobilidade ({origem})")
        else:
            total = int(-(-fim // 1)) + 10
            # tempo decorrido medido na hora, desde a abertura da CLI
            l.append(f"sh N=$(( {total} - $(date +%s) + $(cat {T0}) )); [ $N -gt 0 ] || N=0; "
                     f'echo "espera pela mobilidade: $N s"; sleep $N')
            print(f"  qwen-{p}: fim da mobilidade em {fim} s ({origem}), "
                  f"espera até {total} s depois de abrir a CLI")
        l += [eco("A5"), ASSOC, eco("A6"), "pingall"]
    Path(saida).write_text("\n".join(l + ["exit"]) + "\n", encoding="utf-8")


# ------------------------------------------------ leitura do log
class Log:
    def __init__(self, caminho):
        self.bruto = Path(caminho).read_text(encoding="utf-8", errors="replace").replace("\r", "")
        self.antes, marca, self.cli = self.bruto.partition("*** Starting CLI")
        self.abriu = bool(marca)
        partes = re.split(r"=== (\w+) ===", self.cli.replace("mininet-wifi> ", ""))
        self.sec = dict(zip(partes[1::2], partes[2::2]))
        rc = Path(str(caminho)[:-4] + ".rc")
        m = re.search(r"rc=(\d+)", rc.read_text()) if rc.exists() else None
        self.rc = int(m.group(1)) if m else 0
        self.estourou = self.rc in (124, 137)

    def nos(self, s):
        m = re.search(r"available nodes are:\s*\n(.+)", self.sec.get(s, ""))
        return m.group(1).split() if m else None

    def aps(self):
        """{ap: dict(mac, ssid, mhz)} das saídas de 'iw dev apN-wlan1 info'."""
        d = {}
        for b in re.split(r"(?=Interface \S+-wlan1\b)", self.cli)[1:]:
            b = b[:600]
            g = lambda r: (re.search(r, b) or [None, None])[1]
            d[re.match(r"Interface (\S+)-wlan1", b)[1]] = {
                "mac": g(r"addr (\S+)"), "ssid": g(r"\n\s*ssid (.+)"),
                "mhz": g(r"channel \d+ \((\d+) MHz\)"), "canal": g(r"channel (\d+) ")}
        return d

    def assoc(self, s):
        """{estação: ap ou None}; None se a lista não puder ser lida."""
        m = re.search(r"^\s*(\[\('.*\)\])\s*$", self.sec.get(s, ""), re.M)
        if not m:
            return None
        try:
            lista = ast.literal_eval(m.group(1))
        except (ValueError, SyntaxError):
            return None
        return {n: self.qual_ap(t) for n, t in lista}

    def qual_ap(self, texto):
        mac = re.search(r"Connected to (\S+)", texto)
        if not mac:
            return None
        aps = self.aps()
        ssid = re.search(r"SSID: (.+)", texto)
        ssid = ssid.group(1).strip() if ssid else None
        ssids = [a["ssid"] for a in aps.values()]
        for n, a in aps.items():
            if ssid and a["ssid"] == ssid and ssids.count(ssid) == 1:
                return n
        for n, a in aps.items():
            if a["mac"] == mac.group(1):
                return n
        return "?"

    def ssids(self):
        return {x.strip() for x in re.findall(r"(?:SSID: |\n\s*ssid )([^'\\\n]+)", self.cli)}


def estranhos(cod, log):
    if cod.ssid_dinamico:
        return set()
    padrao = {"new-ssid", "my-ssid"} | {f"{a}-ssid" for a in cod.nomes("ap")}
    return log.ssids() - cod.strings - padrao


# ------------------------------------------------ regras de decisão
def tf(x):
    return SIM if x else NAO


def zero_perda(t):
    m = re.search(r"([\d.]+)% packet loss", t or "")
    return REV if not m else tf(float(m.group(1)) == 0)


def zero_drop(t, obs, c):
    m = re.search(r"Results: (\d+)% dropped(?: \((\d+/\d+))?", t or "")
    if not m:
        obs.append(f"{c}: linha Results não encontrada")
        return REV
    obs.append(f"{c}: {m.group(1)}% dropped" + (f" ({m.group(2)})" if m.group(2) else ""))
    return tf(m.group(1) == "0")


def contar(cod, nos, esperado, exato, obs, c):
    if nos is None:
        obs.append(f"{c}: saída de nodes não encontrada")
        return REV

    def tipo(n):
        t = cod.tipo.get(n)
        if t in ("sta", "ap", "c"):
            return t
        m = re.fullmatch(r"(sta|ap|c)\d+", n)
        return m.group(1) if m else "outro"
    q = {t: sum(tipo(n) == t for n in nos) for t in ("sta", "ap", "c", "outro")}
    if (q["sta"], q["ap"], q["c"]) != esperado:
        obs.append(f"{c}: nós {' '.join(nos)}")
        return REV if q["outro"] else NAO
    if q["outro"]:
        obs.append(f"{c}: há nós além dos pedidos ({' '.join(nos)})")
        return REV if exato else SIM
    return SIM


def enlace(t, cod):
    for a, b in re.findall(r"(\S+)-eth\d+<->(\S+)-eth\d+ \(OK OK\)", t or ""):
        eh = lambda n: cod.tipo.get(n) == "ap" or re.fullmatch(r"ap\d+", n)
        if a != b and eh(a) and eh(b):
            return True
    return False


def inspecao_b5(cod):
    faltam = [r for r, f in (("configureNodes", ("configureNodes", "configureWifiNodes")),
                             ("build", ("build",)), ("CLI", ("CLI",)), ("stop", ("stop",)))
              if not cod.linhas(*f)]
    if cod.ok:
        st = [c for c in cod.chamadas if cod.fn(c) == "start"]
        de_net = [c for c in st if cod.tipo.get(cod.dono(c)) == "net"]
        outros = [c for c in st if c not in de_net]
        ctrl = any(not c.args for c in outros)
        ap = any(c.args for c in outros)
    else:
        de_net = re.findall(r"\bnet\.start\(", cod.texto)
        ctrl = re.search(r"\b(?!net\b)\w+\.start\(\s*\)", cod.texto)
        ap = re.search(r"\.start\(\s*\[", cod.texto)
    if not ctrl:
        faltam.append("start do controlador")
    if not ap:
        faltam.append("start do AP")
    if not faltam:
        return SIM, ""
    if de_net and all(f.startswith("start") for f in faltam):
        return REV, "B5: usa net.start() no lugar de " + " e ".join(faltam)
    return NAO, "B5 por inspeção: falta " + ", ".join(faltam)


def inspecao_a3(cod):
    b, ini, fim = (cod.linhas(x) for x in ("build", "startMobility", "stopMobility"))
    if cod.ok:
        mob = [c.lineno for c in cod.chamadas if cod.fn(c) == "mobility"
               and {"position", "time"} <= {k.arg for k in c.keywords}]
    else:
        mob = [i for i, l in enumerate(cod.texto.splitlines(), 1)
               if re.search(r"\.mobility\(.*position.*time|\.mobility\(.*time.*position", l)]
    t = f"startMobility l.{ini}, mobility com position e time l.{mob}, stopMobility l.{fim}, build l.{b}"
    if not (b and ini and mob and fim):
        return NAO, "A3 por inspeção: falta chamada (" + t + ")"
    ok = max(ini[0], mob[0], fim[0]) < min(b)
    return tf(ok), "" if ok else "A3 por inspeção: mobilidade depois de build (" + t + ")"


def tipo_exec(cod, log):
    """Tipo de erro quando o script não chega à CLI."""
    if log.estourou:
        return "erro de sintaxe ou de execução", f"travamento: estourou o limite (rc={log.rc})"
    i = log.antes.rfind("Traceback")
    if i < 0:
        ult = [l for l in log.bruto.strip().splitlines() if l.strip()][-1:] or [""]
        return "erro de sintaxe ou de execução", "terminou sem abrir a CLI: " + ult[0][:200]
    tb = log.antes[i:]
    quadros = re.findall(r'File "([^"]+)", line (\d+)', tb)
    erro = re.findall(r"^(\w[\w.]*(?:Error|Exception|Interrupt|Exit)\b.*)$", tb, re.M)
    erro = erro[0][:250] if erro else "exceção não identificada"
    do_script = [l for a, l in quadros if a.endswith(cod.nome_arq)]
    ultimo = bool(quadros) and quadros[-1][0].endswith(cod.nome_arq)
    aluc = re.match(r"ModuleNotFoundError|ImportError", erro) or \
        (ultimo and re.match(r"AttributeError|TypeError.*unexpected keyword", erro))
    onde = f" (l.{do_script[-1]})" if do_script else ""
    return ("erro de alucinação" if aluc else "erro de sintaxe ou de execução",
            f"antes da CLI: {erro}{onde}")


def avaliar_um(p, cod, log):
    """Devolve ([6 critérios], tipo de erro, observações)."""
    nivel, pedido = NUM[p]
    esp = pedido == "específico"
    obs, c = [], [NA] * 6
    if nivel == "básico":
        aplicam = [0, 1, 2, 5] + ([3, 4] if esp else [])
    elif nivel == "intermediário":
        aplicam = [0, 1, 2, 3, 5] + ([4] if esp else [])
    else:
        aplicam = list(range(6))
    inspec = None
    if p == 2:
        inspec = (4, *inspecao_b5(cod))
    elif p >= 5:
        inspec = (2, *inspecao_a3(cod))

    def fechar(tipo=None):
        if inspec:
            c[inspec[0]] = inspec[1]
            if inspec[2]:
                obs.append(inspec[2])
        ruins = [i for i in aplicam if c[i] != SIM]
        if tipo is None:
            tipo = "nenhum" if not ruins else \
                ("erro de lógica" if any(c[i] == NAO for i in ruins) else REV)
        return c, tipo, obs

    excecao = "Traceback" in log.antes
    if not log.abriu or excecao or log.estourou:
        tipo, motivo = tipo_exec(cod, log)
        fim = cod.tempo_stop()[0] if p >= 5 else None
        longa = log.estourou and log.abriu and not excecao and fim is not None and fim + 10 >= 240
        for i in aplicam:
            c[i] = REV if longa else NAO
        obs.append(motivo)
        if longa:
            obs.append("a espera pela mobilidade não cabe no limite de 300 s, "
                       "então o estouro pode vir da própria medição")
        elif log.abriu and log.estourou:
            obs.append("a CLI abriu, mas o tempo acabou antes do fim das verificações")
        return fechar(REV if longa else tipo)
    c[0] = SIM

    ruins = estranhos(cod, log)
    if ruins:
        obs.append("contaminação: SSID que não existe no script: " + ", ".join(sorted(ruins)))
        for i in aplicam[1:]:
            c[i] = REV
        return fechar(REV)

    aps, sec, nos = log.aps(), log.sec, None
    if nivel == "básico":
        nos = log.nos("B2")
        c[1] = contar(cod, nos, (2, 1, 1), True, obs, "B2")
        if esp and nos and c[1] == SIM:
            c[1] = tf(set(nos) == {"sta1", "sta2", "ap1", "c0"})
        t = sec.get("B3")
        if t is None or "NameError" in t or "not defined" in t:
            c[2] = REV
            obs.append("B3: verificação não rodou como previsto")
        else:
            macs = re.findall(r"Connected to (\S+) \(on (\S+)-wlan0\)", t)
            doap = {a["mac"] for a in aps.values()}
            if len({e for _, e in macs}) < 2:
                c[2] = NAO
                obs.append(f"B3: {len(macs)} de 2 estações com 'Connected to'")
            else:
                c[2] = SIM if {m for m, _ in macs} <= doap else REV
        if esp:
            a = aps.get("ap1")
            c[3] = tf(a["canal"] == "1" and a["mhz"] == "2412") if a else REV
            if c[3] != SIM:
                obs.append(f"B4: ap1 em canal {a['canal'] if a else 'não lido'}")
        c[5] = zero_perda(sec.get("B6"))
        m = re.search(r"\d+ packets transmitted.*packet loss", sec.get("B6", ""))
        obs.append("B6: " + (m.group(0) if m else "resultado do ping não encontrado"))

    elif nivel == "intermediário":
        nos = log.nos("I2")
        c[1] = contar(cod, nos, (4, 2, 1), False, obs, "I2")
        if esp and nos and c[1] == SIM:
            c[1] = tf({"sta1", "sta2", "sta3", "sta4", "ap1", "ap2", "c0"} <= set(nos))
        c[2] = tf(enlace(sec["I3"], cod)) if "I3" in sec else REV
        if c[2] == NAO:
            obs.append("I3: nenhum enlace direto AP-AP (OK OK) em links")
        a = log.assoc("I4")
        if a is None:
            c[3] = REV
            obs.append("I4: lista de associação não lida")
        else:
            obs.append("I4: " + mostra(a))
            por = [n for n in a.values() if n]
            if esp:
                c[3] = tf(a == {"sta1": "ap1", "sta2": "ap1", "sta3": "ap2", "sta4": "ap2"})
            else:
                c[3] = tf(len(por) == 4 and sorted(por.count(x) for x in set(por)) == [2, 2])
            if "?" in por:
                c[3] = REV
        if esp:
            f = [aps.get(x, {}).get("mhz") for x in ("ap1", "ap2")]
            c[4] = REV if None in f else tf(f == ["2412", "2437"])
            if c[4] != SIM:
                obs.append(f"I5: ap1 {f[0]} MHz, ap2 {f[1]} MHz")
        c[5] = zero_drop(sec.get("I6"), obs, "I6")

    else:
        nos = log.nos("A2")
        c[1] = contar(cod, nos, (6, 2, 1), False, obs, "A2")
        if c[1] == SIM and not enlace(sec.get("A2"), cod):
            c[1] = NAO
            obs.append("A2: nenhum enlace direto AP-AP (OK OK) em links")
        if esp and c[1] == SIM:
            f = [aps.get(x, {}).get("mhz") for x in ("ap1", "ap2")]
            nomes = {f"sta{i}" for i in range(1, 7)} | {"ap1", "ap2", "c0"}
            c[1] = tf(nomes <= set(nos) and f == ["2412", "2462"])
            if c[1] == NAO:
                obs.append(f"A2: ap1 {f[0]} MHz, ap2 {f[1]} MHz, nós {' '.join(nos)}")
        c[3], c[4] = mobilidade(cod, log, esp, obs)
        c[5] = zero_drop(sec.get("A6"), obs, "A6")
    return fechar()


def mostra(a):
    return ", ".join(f"{s} em {n or 'nenhum'}" for s, n in sorted(a.items()))


def mobilidade(cod, log, esp, obs):
    """Critérios A4 e A5."""
    a4, a5 = log.assoc("A4"), log.assoc("A5")
    if a4 is None or a5 is None:
        obs.append("A4/A5: lista de associação não lida")
        return REV, REV
    obs.append("A4: " + mostra(a4))
    obs.append("A5: " + mostra(a5))
    mob = cod.mobilidade()
    prev = {s: (cod.ap_previsto(d.get("ini")), cod.ap_previsto(d.get("fim")))
            for s, d in mob.items()}
    # estação móvel que já tinha chegado ao destino na primeira ASSOC (~6 a 8 s)
    chegou = {s for s, (o, d) in prev.items() if o and d and o != d and a4.get(s) == d
              and isinstance(mob[s].get("t1"), (int, float)) and mob[s]["t1"] <= 8}
    certo = {f"sta{i}": "ap1" if i <= 3 else "ap2" for i in range(1, 7)}
    olhar = {s: n for s, n in a4.items() if s not in chegou}
    if chegou:
        obs.append("A4 sem estado inicial: " + ", ".join(sorted(chegou)) +
                   " já no AP de destino, avaliadas só as demais")
    if not olhar:
        r4 = REV
    elif esp:
        r4 = tf(all(certo.get(s) == n for s, n in olhar.items()))
    else:
        r4 = tf(all(olhar.values()) and (bool(chegou) or len(set(olhar.values())) == 2))
    if "?" in a4.values():
        r4 = REV

    trocas, base = [], False
    for s, fim in a5.items():
        ini = a4.get(s)
        if s in chegou or not ini:
            ini = prev.get(s, (None, None))[0]
            base = base or bool(ini and fim)
        if ini and fim and "?" not in (ini, fim) and ini != fim:
            trocas.append((s, ini, fim))
    if base:
        obs.append("A5: base observado (final) e previsão (inicial)")
    dirs = {(i, f) for _, i, f in trocas}
    r5 = tf({("ap1", "ap2"), ("ap2", "ap1")} <= dirs if esp else bool(trocas))
    obs.append("A5, trocas: " + (", ".join(f"{s} {i}→{f}" for s, i, f in trocas) or "nenhuma"))
    if "?" in a5.values():
        r5 = REV
    if r5 == NAO and "Exception in thread" in log.cli:
        r5 = REV
        obs.append("a thread de mobilidade caiu depois da CLI, o que pode explicar a falta de troca")
    return r4, r5


def avaliar(codigos, logs, saida, prefixo, modelo):
    cab = ("Script;Modelo;Nível;Pedido;Critério 1;Critério 2;Critério 3;Critério 4;Critério 5;"
           "Critério 6;Todos os critérios aplicáveis atendidos?;Ajuste indicado;Veredito;"
           "Tipo de erro;Perda durante deslocamento (%);Observações").split(";")
    linhas = []
    for p in range(1, 7):
        n = f"{prefixo}-{p}"
        nivel, pedido = NUM[p]
        py, lg = Path(codigos) / f"{n}.py", Path(logs) / f"{n}.log"
        if not py.exists():
            na = {1: (3, 4), 2: (), 3: (4,), 4: (), 5: (), 6: ()}[p]
            c = [NA if i in na else NAO for i in range(6)]
            tipo, obs = "resposta sem código", ["a resposta não traz um código completo"]
        else:
            try:
                c, tipo, obs = avaliar_um(p, Codigo(py), Log(lg))
            except Exception as e:  # um log inesperado não pode impedir os outros
                c = [REV] * 6
                tipo, obs = REV, [f"o avaliador falhou neste log ({type(e).__name__}: {e})"]
        ap = [x for x in c if x != NA]
        if all(x == SIM for x in ap):
            todos, ver, ajuste = "sim", "funcional de primeira", "nenhum"
        elif NAO in ap:
            todos, ver = "não", "falha"
            ajuste = "revisar: definir pela leitura do código e do log"
        else:
            todos, ver, ajuste = REV, REV, "nenhum (pendente dos itens revisar)"
        if nivel == "avançado":
            obs.append("perda não medida (etapa PERDA retirada)")
        obs = ["parecer preliminar automático"] + obs
        linhas.append([n, modelo, nivel, pedido, *c, todos, ajuste, ver, tipo,
                       "não medido" if nivel == "avançado" else NA,
                       ". ".join(o.replace(";", ",").replace("\n", " ") for o in obs)])
        print(f"  {n}: {ver} ({tipo})")
    tmp = Path(str(saida) + ".tmp")
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        csv.writer(f, delimiter=";", lineterminator="\r\n").writerows([cab] + linhas)
    tmp.replace(saida)


cmd, args = sys.argv[1], sys.argv[2:]
if cmd == "completa":
    sys.exit(0 if completa(*args) else 1)
elif cmd == "parcial":
    sys.exit(0 if parcial(*args) else 1)
elif cmd == "contaminado":   # sai com 1 se houver SSID estranho
    sys.exit(1 if estranhos(Codigo(args[0]), Log(args[1])) else 0)
elif cmd in ("extrair", "comandos", "avaliar"):
    globals()[cmd](*args)
else:
    sys.exit(f"comando desconhecido: {cmd}")
FIM_PYTHON
