"""Mede contra o gabarito um jogo que já foi processado pelo aplicativo (jogos/<jogo>/), sem processar nada de novo.
As mídias do jogo têm o nome original (o do Steam ou do gravador); data/raw/metadados.csv liga cada nome original ao arquivo do
gabarito (img_XXX). Só entram na nota as mídias do jogo que têm gabarito; mídia com erro ou sem anotação conta como nada achado.
O banco do jogo é lido só para leitura.
Uso: python scripts/avaliar_jogo.py --jogo "Nome do jogo"
Saída: relatório na tela e uma pasta nova em eval/rodadas/<data_hora>_jogo_<jogo>/ (scripts/rodadas.py) com resultado.json, o relatório
completo do avaliador e as previsões já com os nomes do gabarito. O commit gravado é o da medida; a data da execução do jogo vai em
`execucao_do_jogo` (o aplicativo não guarda o commit com que processou)."""
import argparse
import csv
import json
import re
import sqlite3
import sys
import time
from pathlib import Path

import rodadas

RAIZ = rodadas.RAIZ
GABARITO = RAIZ / "data" / "gabarito"
METADADOS = RAIZ / "data" / "raw" / "metadados.csv"

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ap = argparse.ArgumentParser()
ap.add_argument("--jogo", required=True, help="nome da pasta em jogos/")
a = ap.parse_args()

pasta_jogo = RAIZ / "jogos" / a.jogo
if not (pasta_jogo / "gamemind.db").exists():
    sys.exit(f"não é um jogo do GameMind: {pasta_jogo}")
bd = sqlite3.connect(f"file:{(pasta_jogo / 'gamemind.db').as_posix()}?mode=ro", uri=True)
midias = bd.execute("SELECT id, caminho, estado, tempo_leitura_s FROM midia").fetchall()
anotacoes = {i: json.loads(j) for i, j in bd.execute("SELECT midia_id, json FROM anotacao")}
meta = dict(bd.execute("SELECT chave, valor FROM meta").fetchall())
tokens = [json.loads(m) for (m,) in bd.execute("SELECT meta FROM llm")]
bd.close()

with open(METADADOS, encoding="utf-8-sig") as fh:
    do_original = {r["nome_original"]: r["arquivo"] for r in csv.DictReader(fh) if r["nome_original"]}
com_gabarito = {p.stem for p in GABARITO.glob("*.json") if p.name != "entidades.json"}

previsoes = {}   # arquivo do gabarito -> anotação do jogo; mídia com erro ou sem anotação conta como nada achado
for i, caminho, _, _ in midias:
    arquivo = do_original.get(Path(caminho).name)
    if arquivo and Path(arquivo).stem in com_gabarito:
        previsoes[arquivo] = anotacoes.get(i)
if not previsoes:
    sys.exit("nenhuma mídia do jogo tem gabarito (confira data/raw/metadados.csv)")

slug = re.sub(r"[^a-z0-9]+", "-", a.jogo.lower()).strip("-")
rodada, cabecalho = rodadas.nova("jogo", slug)
pred = rodada / "predicoes"
pred.mkdir()
for arquivo, anot in previsoes.items():
    anot = anot or {"entidades": [], "relacoes": []}
    (pred / f"{Path(arquivo).stem}.json").write_text(json.dumps({**anot, "arquivo": arquivo}, ensure_ascii=False, indent=2), encoding="utf-8")
avaliadas, sem_anotacao = len(previsoes), sum(1 for v in previsoes.values() if v is None)

grafo = json.loads((pasta_jogo / "grafo.json").read_text(encoding="utf-8")) if (pasta_jogo / "grafo.json").exists() else {"nos": [], "arestas": []}
quando = time.strftime("%Y-%m-%d %H:%M", time.localtime((pasta_jogo / "grafo.json").stat().st_mtime)) if (pasta_jogo / "grafo.json").exists() else None
estados = {}
for _, _, estado, _ in midias:
    estados[estado] = estados.get(estado, 0) + 1
resultado = {
    **cabecalho, "jogo": a.jogo, "execucao_do_jogo": quando, "ia": json.loads(meta.get("ia", "null")),
    "midias_do_jogo": len(midias), "midias_lidas": estados.get("lida", 0), "midias_com_erro": estados.get("erro", 0),
    "midias_com_gabarito": avaliadas, "gabarito_total": len(com_gabarito), "sem_anotacao": sem_anotacao,
    "leitura_soma_s": round(sum(t or 0 for *_, t in midias)), "entidades_no_grafo": len(grafo["nos"]), "relacoes_no_grafo": len(grafo["arestas"]),
    "respostas_da_ia": len(tokens), "tokens_entrada": sum(t.get("tokens_entrada", 0) for t in tokens),
    "tokens_saida": sum(t.get("tokens_saida", 0) for t in tokens),
    **rodadas.avaliar(pred, rodada / "relatorio.txt")}
saida = rodadas.gravar(rodada, resultado)
print(json.dumps({k: v for k, v in resultado.items() if k != "por_tipo"}, ensure_ascii=False, indent=1))
print("por tipo:", {t: f"{v['acertos']}/{v['gabarito']}" for t, v in resultado["por_tipo"].items()})
print("resultado em", saida)
