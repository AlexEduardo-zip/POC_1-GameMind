# GameMind

Aplicativo desktop (PySide6) que lê capturas e clipes de um jogo (OCR + IA opcional) e gera um grafo de conhecimento num vault do Obsidian. Código e documentação em português.

## Regras do produto (não negociáveis)
- **Nada específico de jogo.** Nenhuma regra, lista ou exemplo no código pode vir do jogo de teste (The Witcher 3). Tudo o que é do jogo é aprendido no processamento. Em comentários, exemplos usam nomes inventados (Aldric, Ravena, Vale Alto).
- **Sem configuração prévia.** Um jogo novo funciona sem o usuário criar ou editar nada. Arquivos "manuais" (`dicionario_manual.json`, região `manual`) são opcionais e nunca necessários.
- **Um jogo não afeta outro.** Tudo o que é aprendido fica em `jogos/<jogo>/` (banco, `dicionario.json`, `regioes.json`, `resumos.json`, vault).
- **Imagens não saem do computador.** Só o Ollama local recebe imagens; IA pública recebe só texto.
- Limites e regras são relativos à própria partida (frações, percentis), não números fixos do jogo de teste.

## Estrutura
- `src/gamemind/nucleo/` — núcleo sem interface: `pipeline.py` (rodada), `dicionario.py`, `regioes.py` + `visao.py` (modelo de imagem), `consolidacao.py`, `canvas.py` (Quadro da partida), `resumos.py`, `chat.py`, `repositorio.py` (SQLite do jogo).
- `src/gamemind/ui/` (janela) e `src/gamemind/cli.py` só chamam o núcleo.
- `src/extracao/` — OCR, gazetteer, conectores de IA (`llm.py` Ollama, `ia_publica.py`). `src/grafo.py`, `src/exportar_vault.py`.
- `tests/` — testes offline. `scripts/` — avaliações. `docs/arquitetura.md` — referência técnica.

## Ambiente (Windows)
- Python: `.venv/Scripts/python.exe` (o `python` do sistema não tem as dependências).
- Ollama: se `curl -s localhost:11434/api/tags` não responder, rode `ollama serve` em segundo plano. Modelos: `qwen2.5:7b` (texto), `qwen2.5vl:7b` (imagem). Se o Ollama devolver resposta vazia ou erro 500 seguido, `ollama stop <modelo>`.
- GPU de 8 GB: os dois modelos de 7B não cabem juntos; trocar entre eles custa ~20 s.

## Testes — escopo reduzido sempre
1. `.venv/Scripts/python.exe -m unittest discover -s tests` (~3 s) e `-m pyflakes src/gamemind` depois de toda mudança. A janela não é importada pelos testes: rode pyflakes nela.
2. Com OCR/IA de verdade: `scripts/avaliar_duplicados.py` (15 capturas de `data/raw/escopo_reduzido`, com cenas suficientes para aprender as regiões; ~3 min com IA). Experimentos próprios: **no máximo 10 capturas**, scripts no scratchpad.
3. `scripts/avaliar_aplicativo.py --conjunto reduzido` (as mesmas 15 capturas, F1 contra o gabarito) só quando o usuário pedir uma medida; `--conjunto all` nunca sem pedido.
- A IA de texto varia até ~0,04 de F1 entre rodadas iguais: compare antes/depois na mesma sessão e não conclua por uma diferença menor que isso.

## Medidas — onde ficam e quando ainda valem
- **Onde:** os scripts de avaliação gravam cada rodada numa pasta nova, `eval/rodadas/<AAAA-MM-DD_HHMMSS>_<medida>_<conjunto>/` (`scripts/rodadas.py`), com `resultado.json` e, ao lado, predições e vaults. Não sobrescreva, mova nem edite rodadas; pasta sem `resultado.json` é rodada interrompida. Fora dali não deve sobrar saída de teste: `eval/predicoes/` é só para exportação manual, e experimentos próprios gravam no scratchpad.
- **Medida velha não vale.** Uma medida vale só para o código em que foi feita. Antes de citar, comparar ou usar uma rodada (ou um número da documentação), confira no `resultado.json` a data, o `commit`, `mudancas_nao_commitadas` e a `ontologia`. Se depois dela houve mudança grande — ontologia, gabarito ou avaliador, pipeline ou consolidação, OCR ou regiões, dicionário, prompt ou modelo da IA, exportação do vault —, não tire conclusão dela: diga que está desatualizada e precisa ser refeita.
- **Depois de mudança grande, refaça:** `avaliar_duplicados` sempre; proponha ao usuário `avaliar_aplicativo --conjunto reduzido` e, antes de atualizar números da documentação, `--conjunto all`. Número na documentação sempre com a data da rodada de onde veio. Se o usuário processou um jogo pela janela, `scripts/avaliar_jogo.py --jogo "<jogo>"` mede essa execução sem reprocessar; ela vale para o código da data da execução (`execucao_do_jogo`), não para mudanças posteriores.
- **Limpeza:** quando uma rodada nova substitui outra da mesma medida e conjunto, a antiga pode ser apagada (com o usuário sabendo). Vaults e saídas de testes antigos não sobem para o git.

## Como trabalhar aqui
- Edite código com a ferramenta Edit. Scripts Python em heredoc para substituir trechos quebram com `\n` e aspas (aconteceu várias vezes); use-os só para trocas simples, sem escapes.
- Comandos longos (avaliações, `ollama pull`) em segundo plano; não reler arquivos que acabou de editar.
- Não commitar sem pedido. `data/raw/` (menos `escopo_reduzido/`, as 15 capturas do teste) e `eval/rodadas/` são ignorados pelo git. De `jogos/` só vai o vault do Witcher 3 Remastered, como referência.

## Documentação — curta
- Cada assunto tem um lugar só: `docs/visao-geral.md` (linguagem simples e resultados), `docs/arquitetura.md` (técnico), `docs/proximos-passos.md` (pendências), `docs/diario.md` (histórico). Aponte para o documento em vez de repetir.
- `docs/arquitetura.md` descreve o que o sistema faz hoje, em poucas linhas por assunto. Constantes, limiares e o porquê de cada detalhe ficam no docstring do código, não na doc.
- Não colar histórico de tentativas nem tabelas de experimento. Resultado medido entra como uma linha em "Resultados" (o número final e a condição).
- README: só visão geral, instalação e comandos.

## Agentes (`.claude/agents/`)
- `testador` — testes unitários, pyflakes e `avaliar_duplicados` (escopo reduzido); devolve só o resumo.
- `avaliador-ia` — experimentos de qualidade e tempo com OCR/Ollama em até 10 capturas, comparando antes e depois.
- `revisor-generico` — revisa o diff contra as regras do produto acima.
- `documentador` — atualiza a documentação depois de uma mudança, sem poluir.
