# Diário de bordo

Registro cronológico resumido. Conclusões do estudo: `docs/estudo-viabilidade.md`; estado do aplicativo: `docs/arquitetura.md`.

## 2026-10-01 a 10-05 · Preparação
- Estrutura do repositório, justificativa, estado da arte e referências; jogo-piloto definido, The Witcher 3 (decisão 001); hardware registrado.
- Guia do gabarito, esquema provisório, scripts de validação e avaliação testados com exemplos; ontologia 0.1, grafo e vault de exemplo, protótipo do exportador.

## 2026-10-07 · Coleta, gabarito e primeiro pipeline
- Ferramentas instaladas (Tesseract, FFmpeg); capturas e clipes coletados e catalogados; teste de fumaça de OCR (bom em menus, ruim em HUD e legenda sobre cena).
- Gabarito inicial anotado e verificado pelo autor; pipeline de exemplo rodado no gabarito real; segunda leva de coleta, com quadros extraídos de clipes para cobrir lacunas.
- Um clipe com conteúdo pessoal na tela foi removido.

## 2026-10-08 · Ontologia e estudo de viabilidade
- Ontologia congelada como 1.0 e emendada para 1.1 (tipo `faccao` e predicado `membro_de`); `evento` e `gera` em reserva (decisão 002).
- Gabarito ampliado e verificado; avaliador com quebra por tipo de entidade, predicado e tipo de tela.
- Rodadas B1 a B5: OCR com dicionário independente, recortes e filtro de brilho, regras por tipo de tela, LLM local em cascata, vídeo por amostragem de quadros e combinação das fontes. Conclusões em `docs/estudo-viabilidade.md`.

## 2026-10-09 a 10-10 · Aplicativo
- Aplicativo `gamemind.py` (núcleo, linha de comando e janela PySide6; decisão 003): um jogo por pasta, vault do Obsidian com canvas, tela de processamento com a captura em leitura e as notas criadas, botões separados para só OCR e para OCR com IA.
- Dicionário de nomes aprendido do texto lido, sem lista escrita à mão (decisão 004).
- Testes de regiões: os recortes ajudam; recortes genéricos leem pior que os calibrados para um jogo; refinar os recortes com a IA local de texto não ajudou.
- Retirado tudo o que era específico do Witcher 3 (decisão 005). Missões, decisões e relações ficam sem fonte até haver um substituto que não dependa de jogo.

## 2026-10-12 · Testes do núcleo
- Ponte entre núcleo e Qt (processamento em thread) e testes offline do núcleo e do conector de IA.

## 2026-11-19 · Versão 0.1.0-beta
- Biblioteca de jogos, assistente de novo jogo (sugere jogos instalados e pastas de captura), chat com a IA sobre o jogo, revisão e resumo das entidades pela IA, temas e guias de ajuda.
- IAs cobradas por token retiradas: só Ollama local ou Claude pelo login da assinatura (`docs/ia-publica.md`).
- Executáveis para Windows e Linux (PyInstaller) e release automática por tag; CI roda os testes sem precisar do Tesseract.

## 2026-11-22 a 11-23 · Leitura nova e ontologia 1.2
- Leitura de 120 capturas novas do Witcher 3 Remastered pela janela: regiões aprendidas em 5 capturas, 107 entidades e 17 relações. O Ollama caiu no meio; a rodada seguinte continuou de onde parou.
- Logs: o servidor do Ollama caiu na primeira rodada; na segunda, 5 de 120 respostas da IA passaram do teto de 700 tokens e foram perdidas, e 1 pedido de clipe passou do contexto de 4.096 tokens.
- Análise das missões: 5 das 8 propostas da IA eram missões reais, 4 chegaram ao grafo, mas só 1 com o tipo certo.
- Ontologia 1.2: saem decisão, evento e `gera`; missão fica (decisão 006). O gabarito não mudou; o avaliador ignora o que saiu.

## 2026-11-27 · Medidas organizadas e execução de 2026-11-22 medida
- Saídas de testes antigos apagadas; cada rodada de medida agora fica em `eval/rodadas/`, com commit e versão da ontologia (`scripts/rodadas.py`).
- A leitura de 2026-11-22 não era de capturas novas: 119 das 120 mídias são do conjunto de teste, com o nome original. Medida sem reprocessar (`scripts/avaliar_jogo.py`) nas 56 que têm gabarito: entidades F1 0,68 (acha 72, acerta 65 de 100), ligações F1 0,10, missões 1 de 25.

Pendências: `docs/proximos-passos.md`.
