"""Esquema do GameMind, versão 1.2 da ontologia (ver docs/ontologia.md).
Formato do gabarito e da saída da extração. Decisão e evento saíram na 1.2 (decisão 006): anotações antigas com eles passam
por `filtrar()` antes de virar `Anotacao`."""
from typing import Literal

from pydantic import BaseModel, Field

TipoEntidade = Literal["personagem", "criatura", "local", "missao", "item", "faccao"]
Predicado = Literal[
    "participa_de",   # personagem/criatura -> missão
    "ocorre_em",      # missão -> local
    "localizado_em",  # personagem/criatura/item -> local
    "parte_de",       # local -> local; missão -> missão
    "concede",        # personagem -> missão
    "obtido_em",      # item -> missão
    "membro_de",      # personagem/criatura -> facção
    "relacionado_a",  # personagem/criatura -> personagem/criatura (usar `rotulo`)
]
TIPOS = set(TipoEntidade.__args__)
PREDICADOS = set(Predicado.__args__)
SIMETRICOS = {"relacionado_a"}  # relações sem direção: (A, B) e (B, A) são a mesma
TipoTela = Literal["dialogo", "escolhas", "diario", "item", "mapa", "glossario", "hud", "cutscene", "outro"]


class Entidade(BaseModel):
    nome: str
    tipo: TipoEntidade
    subtipo: str = ""    # opcional, não avaliado (ex.: principal, secundaria, contrato, ingrediente)
    estado: str = ""     # opcional, só para missão (ativa, disponivel, concluida, falhou)
    evidencia: str = ""  # trecho visível na tela que justifica a anotação


class Relacao(BaseModel):
    sujeito: str
    predicado: Predicado
    objeto: str
    rotulo: str = ""     # opcional, não avaliado (ex.: "ex-amante" em relacionado_a)
    evidencia: str = ""


class Anotacao(BaseModel):
    arquivo: str                      # nome do screenshot ou vídeo
    tipo_tela: TipoTela
    entidades: list[Entidade] = Field(default_factory=list)
    relacoes: list[Relacao] = Field(default_factory=list)
    observacoes: str = ""


def filtrar(ann: dict, tipo_de: dict[str, str] | None = None) -> tuple[dict, int]:
    """Tira de uma anotação (dict) o que está fora da ontologia: entidades de tipos removidos e relações com predicado removido
    ou com uma ponta de tipo removido. `tipo_de` (nome -> tipo) ajuda a saber o tipo de uma ponta que não está nas entidades
    da própria anotação. Devolve a anotação filtrada e quantos itens saíram."""
    ents = ann.get("entidades", [])
    tipos = {**(tipo_de or {}), **{e.get("nome", ""): e.get("tipo", "") for e in ents}}
    fica_e = [e for e in ents if e.get("tipo") in TIPOS]

    def valida(r: dict) -> bool:
        pontas = (tipos.get(r.get("sujeito", ""), ""), tipos.get(r.get("objeto", ""), ""))
        return r.get("predicado") in PREDICADOS and not any(t and t not in TIPOS for t in pontas)

    rels = ann.get("relacoes", [])
    fica_r = [r for r in rels if valida(r)]
    return {**ann, "entidades": fica_e, "relacoes": fica_r}, (len(ents) - len(fica_e)) + (len(rels) - len(fica_r))
