# Estado da arte e soluções correlatas

Busca enxuta, não exaustiva (2026-10-01). Referências completas e o que foi verificado em cada uma: `docs/referencias.md`.

## O que já existe
| Área | O que existe | Até onde chegou | O que falta para o GameMind |
|---|---|---|---|
| Grafos de conhecimento com LLM | Construção em três etapas (ontologia, extração, fusão), com ou sem esquema (BIAN, 2025; EHRLINGER; WÖSS, 2016; JI et al., 2021) | Maduro para texto; memória dinâmica e grafos multimodais são direções futuras | Aplicar a conteúdo visual de gameplay |
| OCR em cenas | Detecção e reconhecimento com aprendizado profundo; Tesseract como motor clássico (LONG; HE; YAO, 2021; SMITH, 2007; JUNG; KIM; JAIN, 2004) | Bom em imagens estáticas, com desafios abertos | Fontes estilizadas e fundos variáveis de jogos |
| Vídeo com LLM | Modelos que raciocinam sobre vídeo (TANG et al., 2023) | Avançado, porém pesado | Caber em hardware doméstico (8 GB de VRAM) |
| Grafos em jogos | Mundos de jogos de texto a partir de enredos (AMMANABROLU et al., 2020); missões e diálogos em RPG com grafo e LLM (ASHBY et al., 2023); diálogos a partir de grafos montados de wikis (NANANUKUL; WONGKAMJAN, 2024) | O grafo serve para **gerar** conteúdo | Partir do que **o jogador viu** |
| Gestão pessoal do conhecimento | "Segundo cérebro" (FORTE, 2022); notas ligadas no Obsidian (OBSIDIAN, 2026) | Depende de entrada manual | Preenchimento automático a partir da gameplay |

## Soluções correlatas
Avaliadas pelas descrições publicadas; não foram testadas.

| Solução | Analisa a gameplay? | Reflete a partida do jogador? | Limitação frente ao GameMind |
|---|---|---|---|
| Wikis e guias de fãs | Não | Não | Genéricos, sem estado da partida, risco de spoiler |
| Diário e glossário do jogo | Não | Parcial | Estáticos, limitados ao previsto pelos desenvolvedores |
| OBS e overlays | Não | Não | Gravam, não interpretam |
| Obsidian, Notion, Roam | Não | Sim, à mão | Entrada manual |
| Plugins do Obsidian Vision Recall e Note Maker AI | Não | Parcial | Screenshots viram notas, mas sem grafo de entidades de jogo nem cuidado com spoiler |
| Pôster Argus (Graphics Interface 2026) | Sim | Não | Segmentação, OCR e LLM sobre gameplay para acessibilidade, sem memória do jogador |

## Lacuna
As peças existem separadas: extração de grafos com LLM, OCR, modelos de vídeo, grafos em jogos e notas no Obsidian. Entre os trabalhos consultados, nenhum as combina para montar uma memória do jogador a partir da própria gameplay. O GameMind é essa integração, com IA local por padrão.
