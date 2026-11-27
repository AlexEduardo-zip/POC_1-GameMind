# GameMind

Análise de conteúdo e construção de grafos de conhecimento a partir da jornada do jogador.
POC I · DCC/UFMG · Aluno: Alex Eduardo Alves dos Santos · Orientador: Lucas N. Ferreira
Repositório: https://github.com/AlexEduardo-zip/POC_1-GameMind

O GameMind lê o que o jogador já viu na tela (screenshots e clipes), aprende os nomes do jogo e, com IA local, extrai entidades e relações, que organiza num grafo exportado como vault do Obsidian. Não tem configuração prévia nem nada específico de jogo; o estudo de viabilidade foi feito com The Witcher 3 (pt-BR).

**Estado (2026-11-27):** versão 0.1.0-beta para Windows e Linux. Na execução de 2026-11-22 com a IA local (120 mídias, medida nas 56 que têm gabarito), acha 72 de cada 100 entidades, com 65 de acerto; ligações ainda são poucas. Missões aparecem pelos avisos do jogo, mas com o tipo errado; decisões e eventos saíram da ontologia (decisão 006). Resultados: `docs/visao-geral.md`; pendências: `docs/proximos-passos.md`.

## Documentação
| Documento | Para quê |
|---|---|
| `docs/visao-geral.md` | **Comece aqui**: o que o app faz, modos, resultados, tempo e recursos, em linguagem simples |
| `docs/arquitetura.md` | Referência técnica: módulos, rodada de processamento, dados, interface, medidas |
| `docs/estudo-viabilidade.md` | Conclusões do estudo de viabilidade |
| `docs/decisoes/` | 001 jogo-piloto, 002 ontologia, 003 aplicativo, 004 dicionário aprendido, 005 sem configuração por jogo, 006 sem decisões e eventos |
| `docs/ontologia.md` | Ontologia 1.2: tipos, relações e regras de identidade |
| `docs/coleta.md`, `docs/gabarito.md` | Material coletado; regras de anotação e de comparação do gabarito |
| `docs/ia-publica.md` | IAs disponíveis e como usar o Claude pelo login da assinatura |
| `docs/justificativa.md`, `docs/estado-da-arte.md`, `docs/referencias.md` | Justificativa, trabalhos relacionados e referências |
| `docs/proximos-passos.md`, `docs/diario.md` | Pendências; histórico resumido |

## Código e dados
| Caminho | O que é |
|---|---|
| `gamemind.py`, `src/gamemind/` | Aplicativo: núcleo sem interface (`nucleo/`), janela PySide6 (`ui/`) e linha de comando |
| `src/extracao/` | OCR e recortes, busca de nomes, conectores de IA (Ollama e Claude Code) e vídeo |
| `src/schema.py`, `src/ontologia.json`, `src/grafo.py`, `src/exportar_vault.py` | Esquema e ontologia; grafo e exportador para o Obsidian |
| `tests/` | Testes offline (`python -m unittest discover -s tests`) |
| `scripts/` | `avaliar_aplicativo.py` (F1 contra o gabarito), `avaliar_jogo.py` (F1 de um jogo já processado), `avaliar_duplicados.py` (nomes duplicados no grafo), `testar_conector.py`, `validar_gabarito.py`, `check_env.py` |
| `eval/avaliar.py` | Precisão, revocação e F1 (total e por tipo) contra o gabarito |
| `data/raw/` | Material coletado (só `escopo_reduzido/` é versionado): `screenshots/`, `videos/`, `all/`, `escopo_reduzido/`, `metadados.csv` |
| `data/gabarito/` | Gabarito do jogo-piloto (+ `exemplo/`): só para medir, o app não o usa |
| `empacotamento/` | PyInstaller, ícone e notas da versão |

## Executável (beta)
Baixe o pacote do seu sistema em [Releases](https://github.com/AlexEduardo-zip/POC_1-GameMind/releases), extraia e abra `GameMind`. Tesseract e, para a IA, Ollama ou Claude Code são instalados à parte (as notas da versão explicam). Uma tag `v*` faz o workflow `.github/workflows/release.yml` compilar e publicar. Localmente:
```bash
pip install pyinstaller
python empacotamento/gerar_icone.py && pyinstaller --noconfirm empacotamento/gamemind.spec   # -> dist/GameMind/
```

## Instalação (código-fonte)
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    Linux: source .venv/bin/activate
pip install -r requirements-app.txt     # requirements.txt + PySide6
python scripts/check_env.py             # também precisa de Tesseract (com o idioma dos jogos), FFmpeg e, para a IA local, Ollama
ollama pull qwen2.5:7b                  # IA de texto
ollama pull qwen2.5vl:7b                # opcional: modelo de imagem, aprende uma vez as regiões de texto de cada jogo
```

## Comandos
```bash
python gamemind.py                        # janela
python gamemind.py diagnostico            # verifica Tesseract, FFmpeg e a IA
python gamemind.py jogos                  # lista os jogos
python gamemind.py processar --jogo "Meu jogo" --pasta "<pasta de capturas>" [--ia ollama|claude-code|nenhuma] [--observar]
python gamemind.py limpar --jogo "Meu jogo" [--tudo]          # apaga o que o app gerou no vault (--tudo: recomeça o jogo)
python gamemind.py exportar-anotacoes --jogo "Meu jogo" --saida eval/predicoes/app
```
Cada jogo fica em `jogos/<jogo>/`, ao lado do programa: banco SQLite, nomes aprendidos, regiões de leitura, grafo e `vault/` (abra essa pasta como vault no Obsidian). No vault, `Quadro da partida.canvas` mostra o mundo, e as notas trazem as capturas e quem apareceu junto nas mesmas telas.

## Medir
```bash
python scripts/validar_gabarito.py data/gabarito
python scripts/avaliar_aplicativo.py --conjunto reduzido      # 15 capturas; --conjunto all = as 133 mídias
python scripts/avaliar_jogo.py --jogo "Meu jogo"               # mede um jogo já processado, sem reprocessar
python eval/avaliar.py --gab data/gabarito/exemplo --pred eval/exemplo_pred   # teste do avaliador com os exemplos
cd src && python grafo.py --gab ../data/gabarito/exemplo --saida ../grafo.json && cd ..     # grafo e vault só com os exemplos
python src/exportar_vault.py --grafo grafo.json --saida vault_output
```
