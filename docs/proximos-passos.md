# Próximos passos

Atualizado em 2026-11-23. Única lista de pendências; o histórico está em `docs/diario.md`.

## Onde estamos no cronograma da proposta
| Semanas | Atividade | Situação |
|---|---|---|
| 1–2 | Revisão, jogo-piloto, coleta | Concluída (`docs/coleta.md`, decisão 001) |
| 3–4 | Ontologia e esquema do grafo | Concluída: ontologia 1.2 (decisões 002 e 006) |
| 5–7 | Estudo de viabilidade (screenshot, vídeo e combinação) | Concluído (`docs/estudo-viabilidade.md`) |
| 8–10 | Camada de extração | IA local feita; Claude pelo login da assinatura pronto, **sem comparação medida** (IAs por token retiradas por enquanto) |
| 11–12 | Exportação Markdown/Obsidian e JSON | Pronta (notas, canvas e `grafo.json`); falta o modelo de nota definitivo |
| 13–14 | Protótipo integrado (pasta → vault) | Pronto: aplicativo independente de jogo (decisões 003 a 005), publicado como 0.1.0-beta para Windows e Linux |
| 15 | Avaliação comparativa e ajustes | A fazer |
| 16 | Consolidação e relatório | A fazer |

## A fazer, em ordem
1. **Tipo das missões.** Na execução de 2026-11-22, só 1 das 25 missões do gabarito foi achada; das 5 visíveis nos avisos, 4 chegaram ao grafo, mas só 1 como missão (decisão 006). Correções, todas sem regra de jogo:
   - quando o texto da captura tem um aviso de missão ("MISSÃO ATUALIZADA!", "nova missão", a lista de missões do diário), o tipo `missao` dado pela IA vale mais que o voto das outras capturas e que a revisão;
   - tirar do nome prefixos de aviso ("Nova Missão -") antes da validação, que hoje descarta o nome como "nome comum";
   - não aceitar como missão um nome que o dicionário já tem como facção ("Caçada Selvagem").
2. **Relações com mais lastro.** Na mesma leitura, várias relações estavam erradas ("Geralt membro_de Nilfgaard", "Afogadores relacionado_a Grifo"). Caminhos: exigir indício no texto também para `relacionado_a`, e ler a tela com a posição de cada linha para que o modelo de visão diga o papel de cada uma (o mecanismo já existe para as regiões, `regioes.py`).
3. **Respostas e pedidos longos da IA.** Na leitura de 2026-11-22, 5 de 120 respostas passaram de 700 tokens de saída e foram perdidas, e o pedido de 1 clipe passou de 4.096 tokens de contexto. Subir o teto de saída da extração (`num_predict`, hoje 700, como os 1.200 de `perguntar`) e limitar o texto de clipe pelo tamanho em tokens, não só em linhas.
4. **Medir em outro jogo e em telas novas.** A execução de 2026-11-22 usou as mesmas capturas do conjunto de teste, não telas novas. Coletar e anotar capturas de um segundo jogo, sem mexer em regras nem prompt. É a única forma de saber se o aplicativo generaliza e o quanto os números atuais, ajustados no mesmo material, estão otimistas.
5. **Comparar o Claude com a IA local.** Rodar `python scripts/testar_conector.py claude-code` e `python scripts/avaliar_aplicativo.py --ia claude-code` e comparar acerto e tempo (`docs/ia-publica.md`).
6. **Modelo de nota definitivo** e seção do usuário preservada dentro das notas geradas.
7. **Avaliação final e relatório** (Semanas 15–16): ampliar o gabarito (cobre 56 das 120 mídias da execução de 2026-11-22) e registrar a estratégia de entrada final numa decisão.

## Pendências menores
- Medir só com OCR no código atual (`scripts/avaliar_aplicativo.py --conjunto reduzido --so sem_ia`): a última medida desse modo é de 2026-10-10 e não vale mais.
- O registro só aparece na janela: gravá-lo também num arquivo do jogo, para analisar uma rodada depois.
- Quando o Ollama cai no meio, a rodada para na primeira recusa; tentar de novo por alguns segundos antes de parar. O ícone do Ollama na bandeja desta máquina não sobe o servidor sozinho (desde 2026-11-20): use `ollama serve`.
- `scripts/check_env.py` e `scripts/validar_gabarito.py` só funcionam dentro do `.venv` (precisam de `pydantic`).
- No Obsidian, abra como vault a pasta `jogos/<jogo>/vault` (ou `vault_output/` no exemplo), não a raiz do repositório.
