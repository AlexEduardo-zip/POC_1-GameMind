# Justificativa do projeto

Citações no formato autor-data; lista completa em `docs/referencias.md`, panorama em `docs/estado-da-arte.md`.

## 1. Problema
Jogos longos (RPGs, aventuras) acumulam centenas de personagens, locais, missões, itens e decisões ao longo de dezenas de horas. Entre sessões espaçadas, o jogador esquece quem é um personagem secundário, o que resultou de uma decisão ou onde deixou um item. Diários e códices dos jogos são estáticos; wikis e guias são genéricos, não refletem a partida e podem trazer spoilers; aplicativos de notas dependem de entrada manual.

## 2. Lacuna
- Grafos de conhecimento já são usados em jogos para **gerar** conteúdo (diálogos, missões, mundos), não para **ajudar o jogador a lembrar** (AMMANABROLU et al., 2020; ASHBY et al., 2023; NANANUKUL; WONGKAMJAN, 2024).
- Plugins do Obsidian transformam screenshots em notas, mas sem grafo de entidades de jogo nem cuidado com spoiler.
- Há análise de gameplay com OCR e modelo de linguagem, mas voltada à acessibilidade (pôster Argus, Graphics Interface 2026).
- Entre os trabalhos consultados, nenhum parte do **conteúdo que o jogador já viu** para montar uma memória persistente e consultável.

## 3. Proposta
O GameMind analisa screenshots e clipes da própria gameplay, extrai entidades e relações e as organiza num grafo exportado como vault do Obsidian (e JSON). O POC I cobre a camada de análise e um aplicativo de teste (versão 0.1.0-beta); captura automática, instalador e teste com jogadores ficam para o POC II.

## 4. Por que cada decisão
| Decisão | Justificativa |
|---|---|
| Grafo de conhecimento | Os elementos de um jogo têm relações naturais: personagem participa de missão, missão ocorre em local (EHRLINGER; WÖSS, 2016; JI et al., 2021) |
| Esquema simples e fixo | LLMs extraem com ou sem esquema (BIAN, 2025); um esquema pequeno facilita extrair, validar e avaliar |
| Comparar screenshot, vídeo e combinação | Vídeo guarda contexto temporal, mas custa mais (TANG et al., 2023): a escolha foi medida, não presumida |
| OCR com Tesseract e recortes ampliados | Texto de cena tem desafios em aberto (LONG; HE; YAO, 2021); o Tesseract (SMITH, 2007) bastou com pré-processamento nas regiões de texto pequeno |
| IA local por padrão, Claude opcional | Privacidade e nenhum custo por uso; o Claude entra pelo login da assinatura e recebe só texto |
| Obsidian/Markdown | Dispensa um visualizador de grafo próprio e é formato aberto (OBSIDIAN, 2026) |
| Processamento depois da sessão | Não disputa CPU e GPU com o jogo |
| Jogo-piloto The Witcher 3 | Muitas decisões com consequência, rede densa de personagens, locais e missões, e diário e glossário no jogo que ajudam a montar o gabarito (decisão 001) |

## 5. Perguntas do POC I e respostas
| Pergunta | Resposta (detalhe em `docs/estudo-viabilidade.md` e `docs/arquitetura.md`, seção 10) |
|---|---|
| Screenshot, vídeo ou combinação? | Combinação: as fontes se completam. Vídeo só funciona com um quadro a cada 2 s |
| IA local ou pública? | A IA local de 7B cabe numa GPU de 8 GB e dobra as entidades achadas; o Claude ainda não foi comparado |
| Um esquema simples basta? | Sim: a ontologia 1.2 (6 tipos, 8 relações) cobre as perguntas sobre quem, onde, grupo e missões; decisões e eventos saíram por não serem reconhecíveis no texto (decisão 006) |

Medidas usadas: precisão, revocação e F1 de entidades e relações contra o gabarito anotado à mão, tempo por mídia e memória de vídeo.

## 6. Limitações assumidas
Um jogo-piloto, conjunto de teste pequeno coletado à mão, gabarito feito por uma pessoa e nenhuma avaliação com jogadores (prevista para o POC II).

## 7. Parágrafo para introdução ou resumo
Jogos eletrônicos de longa duração acumulam informações narrativas que o jogador tende a esquecer entre sessões, e os recursos atuais (diários, wikis e aplicativos de notas) são estáticos, genéricos ou manuais. Embora grafos de conhecimento já sejam usados em jogos para gerar missões e diálogos (ASHBY et al., 2023; NANANUKUL; WONGKAMJAN, 2024), eles raramente são construídos a partir do que o próprio jogador viu. O GameMind analisa screenshots e vídeos da gameplay e os organiza num grafo de conhecimento consultável, exportado como vault do Obsidian, com IA local por padrão. Esta etapa avalia a viabilidade da camada de análise.
