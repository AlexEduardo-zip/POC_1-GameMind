"""Onde as medidas ficam guardadas: uma pasta por rodada, nunca sobrescrita,
eval/rodadas/<AAAA-MM-DD_HHMMSS>_<medida>_<conjunto>/, com resultado.json e, ao lado, o que a medida gerou (predições, vaults).

O resultado.json começa com o que é preciso para saber se a medida ainda vale para o código atual: data, commit, se havia
mudanças não commitadas no código e a versão da ontologia. Uma pasta sem resultado.json é uma rodada interrompida."""
import json
import re
import subprocess
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTA_RODADAS = RAIZ / "eval" / "rodadas"
CODIGO = ("src", "scripts", "eval/avaliar.py", "gamemind.py", "data/gabarito", "data/gabarito_duplicados")


def _git(*args: str) -> str | None:
    try:
        return subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8", cwd=RAIZ, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def nova(medida: str, conjunto: str) -> tuple[Path, dict]:
    """Cria a pasta da rodada e devolve (pasta, cabeçalho do resultado.json)."""
    agora = time.localtime()
    pasta = PASTA_RODADAS / f"{time.strftime('%Y-%m-%d_%H%M%S', agora)}_{medida}_{conjunto}"
    pasta.mkdir(parents=True)
    sujo = _git("status", "--porcelain", "--", *CODIGO)
    cab = {"data": time.strftime("%Y-%m-%d %H:%M", agora), "medida": medida, "conjunto": conjunto,
           "commit": _git("rev-parse", "--short", "HEAD"), "mudancas_nao_commitadas": None if sujo is None else bool(sujo),
           "ontologia": json.loads((RAIZ / "src" / "ontologia.json").read_text(encoding="utf-8"))["versao"]}
    return pasta, cab


def avaliar(pred: Path, relatorio: Path | None = None) -> dict:
    """Roda eval/avaliar.py sobre a pasta de previsões e devolve o total (entidades e relações) e os acertos por tipo de entidade.
    Com `relatorio`, grava ali o relatório completo do avaliador."""
    rel = subprocess.run([sys.executable, str(RAIZ / "eval" / "avaliar.py"), "--pred", str(pred)], capture_output=True, text=True,
                         encoding="utf-8", cwd=RAIZ).stdout
    if relatorio:
        relatorio.write_text(rel, encoding="utf-8")
    res = {}
    for chave, nome in (("entidades", "Entidades"), ("relacoes", "Relações")):
        m = re.search(rf"TOTAL {nome}.*?precisão=([\d.]+) revocação=([\d.]+) F1=([\d.]+)", rel)
        res[chave] = {"precisao": float(m[1]), "revocacao": float(m[2]), "f1": float(m[3])}
    res["por_tipo"] = {}
    for l in rel.split("Entidades por tipo de entidade")[1].split("Relações por predicado")[0].splitlines():
        m = re.match(r"\s+(\w+)\s+(\d+)\s+(\d+)\s+(\d+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)", l)
        if m:
            res["por_tipo"][m[1]] = {"gabarito": int(m[2]), "previsto": int(m[3]), "acertos": int(m[4]), "f1": float(m[7])}
    return res


def gravar(pasta: Path, resultado: dict) -> Path:
    saida = pasta / "resultado.json"
    saida.write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")
    return saida
