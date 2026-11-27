# Decisão 006 · Decisão e evento saem da ontologia; missão fica (versão 1.2)

- Data: 2026-11-23
- **Decisão: retirar os tipos `decisao` e `evento` e o predicado `gera`. A ontologia 1.2 fica com 6 tipos (personagem, criatura, local, missão, item, facção) e 8 relações. Missão continua; o problema dela é o tipo, não a leitura do nome.**

## Por que decisão e evento saem
- **Decisão** é uma opção de diálogo; só se reconhece pela lista de escolhas na tela, e qual foi escolhida só se deduz pela fala seguinte. Sem as regras de tela de um jogo (decisão 005), o app achou 0 de 7 decisões no teste geral, e na leitura de 2026-11-22 a IA não propôs nenhuma.
- **Evento** e `gera` nunca tiveram uso no gabarito; a única proposta na leitura de 2026-11-22 ("Cerco", de "Especialista em Cerco Kaedweni") estava errada.

## Por que missão fica
Na leitura de 2026-11-22 (120 mídias, IA local), o texto lido trouxe avisos genéricos de missão ("MISSÃO ATUALIZADA!", "MISSÃO COMPLETADA!", "Você recebeu uma nova missão", "Contrato: …") e a lista "MISSÕES PRINCIPAIS" do diário. Das 5 missões reais visíveis, 4 chegaram ao grafo, mas só 1 com o tipo certo:

| Missão real | No grafo | Por quê |
|---|---|---|
| Contrato: O Demônio do Poço | missão "O Demônio do Poço" | correta (o gabarito inclui o prefixo "Contrato:") |
| Lilás e Groselha | personagem, 16 capturas | noutras capturas a IA a tipou como personagem; o dicionário guardou esse tipo e a revisão manteve |
| O Monstro de Pomar Branco | criatura, 5 capturas | a palavra "Monstro" e as telas do bestiário puxaram o tipo |
| Uma frigideira nos trinques | item "Frigideira nos Trinques" | noutras capturas a IA a tipou como item |
| Contrato: Mais Procurado de Skellige | ausente | o nome veio com "Nova Missão -" na frente e foi descartado como nome comum |

Além disso, "Caçada Selvagem" (uma facção) entrou como missão. Rodando só a validação sobre as respostas guardadas, as 4 missões perdidas por tipo passam: a perda acontece depois, quando as capturas votam o tipo do nome e a revisão das entidades o confirma. As correções não exigem regras de jogo (`docs/proximos-passos.md`).

## O que muda
- `src/ontologia.json` (1.2, com a lista do que saiu) e `src/schema.py`; `schema.filtrar()` tira decisões e eventos de anotações antigas.
- O pedido ao LLM não cita evento e pede para não anotar opções de diálogo. Canvas e vault não têm mais listas nem pastas de decisões e eventos.
- **O gabarito não muda**: as 7 decisões antigas (e as relações delas) ficam nos arquivos e são ignoradas pelo validador e pelo avaliador, dos dois lados.

## Efeito nas medidas
No teste geral de 2026-10-10, recalculado com a 1.2 sobre as mesmas predições, o gabarito passa a ter 236 entidades e 46 relações; os números quase não mudam (`docs/arquitetura.md`, seção 10).
