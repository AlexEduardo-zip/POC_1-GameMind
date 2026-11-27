# Ontologia do GameMind (versão 1.2, 2026-11-23)

Fonte de verdade: `src/ontologia.json` e `src/schema.py`. Fechamento da 1.0/1.1: decisão 002; retirada de decisão e evento na 1.2: decisão 006.

## Princípios
- **Simples:** 6 tipos e 8 relações, focados no contexto do mundo (quem, onde, de qual grupo) e nas missões que aparecem na tela.
- **Só o que o jogador viu:** cada elemento nasce de uma fonte (screenshot ou clipe), o que evita spoiler.
- **Reconhecível sem regras de jogo:** só ficam tipos que o texto lido permite achar em qualquer jogo.
- **Avaliável:** tudo o que está aqui pode ser anotado no gabarito e comparado com a previsão.
- **Reaproveitável:** o que é específico do jogo vai em `subtipo`, texto livre e não avaliado.

Método: roteiro simplificado de Noy e McGuinness (2001): escopo e perguntas, termos, classes, relações, atributos e exemplos.

## Perguntas que o grafo responde
| Pergunta do jogador | Como o grafo responde |
|---|---|
| Quem é X e onde o vi? | nota da entidade, com `localizado_em`, as capturas e quem foi visto junto |
| Que missões vi e onde? | missões com `estado` e `ocorre_em` |
| Quem me deu essa missão? Quem participou? | `concede`, `participa_de` |
| Onde achei este item? | `localizado_em` ou `obtido_em` |
| A que grupo X pertence? | `membro_de` |
| Como X e Y se relacionam? | `relacionado_a` com `rotulo` |

## Tipos
| Tipo | Definição | Subtipos sugeridos (texto livre) | Exemplo |
|---|---|---|---|
| personagem | Pessoa ou ser com nome próprio e papel na história | protagonista, aliado, comandante | Vesemir |
| criatura | Monstro ou animal do bestiário, espécie ou indivíduo nomeado | grifo, espectro | Grifo |
| local | Região, cidade, construção ou ponto de interesse | região, cidade, taverna | Pomar Branco |
| missao | Missão principal, secundária, contrato ou caça ao tesouro | principal, secundaria, contrato | O Monstro de Pomar Branco |
| item | Objeto, arma, ingrediente, fórmula ou livro | ingrediente, fórmula, arma, livro | Carta de Yennefer |
| faccao | Grupo organizado com nome próprio (reino, exército, ordem, escola) | reino, exército, escola | Nilfgaard, Escola do Lobo |

Regras de fronteira:
- **Facção × local:** "Nilfgaard" como povo ou exército é facção; "Guarnição Nilfgaardiana" como lugar é local.
- **Missão × criatura:** "O Monstro de Pomar Branco" no aviso de missão é missão; o monstro em si, no bestiário, é criatura.
- **Só nome escrito:** vale o nome visível na tela; relações entre facções (aliança, guerra) ficam de fora.
- **Glossário:** se a entrada descreve personagem, local ou criatura, usa-se o tipo correspondente; conceitos abstratos ficam fora.

## Relações
| Predicado | Domínio → alcance | Significado | Exemplo |
|---|---|---|---|
| participa_de | personagem, criatura → missão | Atua na missão | Vesemir participa_de Lilases e Groselhas |
| ocorre_em | missão → local | Onde acontece | O Monstro de Pomar Branco ocorre_em Pomar Branco |
| localizado_em | personagem, criatura, item → local | Onde está ou foi encontrado | Geralt localizado_em Pomar Branco |
| parte_de | local → local; missão → missão | Um lugar dentro de outro; etapa de uma missão | Taverna de Pomar Branco parte_de Pomar Branco |
| concede | personagem → missão | Quem dá a missão | quem assina o contrato no quadro de avisos |
| obtido_em | item → missão | Recompensa de uma missão | item recebido ao concluir a missão |
| membro_de | personagem, criatura → facção | Pertence ao grupo | Vesemir membro_de Escola do Lobo |
| relacionado_a | personagem, criatura → personagem, criatura | Vínculo entre eles, com `rotulo` | Yennefer de Vengerberg relacionado_a Geralt de Rívia ("ex-amantes") |

`rotulo` guarda o tipo de vínculo (aliado, inimigo, mentor, familiar) e não entra na avaliação.

```mermaid
flowchart LR
  personagem -->|participa_de| missao
  criatura -->|participa_de| missao
  personagem -->|concede| missao
  missao -->|ocorre_em| local
  missao -->|parte_de| missao
  item -->|obtido_em| missao
  personagem -->|localizado_em| local
  criatura -->|localizado_em| local
  item -->|localizado_em| local
  local -->|parte_de| local
  personagem -->|membro_de| faccao
  criatura -->|membro_de| faccao
  personagem -->|relacionado_a| personagem
  criatura -->|relacionado_a| personagem
```

## Atributos
- **Por item anotado** (`src/schema.py`): nome, tipo, subtipo, estado (só missão: ativa, disponivel, concluida ou falhou; `disponivel` é o contrato visto no quadro de avisos e ainda não aceito) e evidência.
- **No grafo** (`src/grafo.py`): nome canônico, aliases, tipo, subtipo, estado (o mais recente vence), descrição, `primeira_vez` (arquivo em que apareceu primeiro, na ordem do jogo) e fontes; nas arestas, rótulo e fontes.

## Identidade e fusão
- Chave: nome canônico normalizado (sem acento nem maiúsculas); o tipo não entra na chave.
- Aliases apontam para o nome canônico ("Geralt" e "Lobo Branco" para "Geralt de Rívia").
- Mesmo nome para tipos diferentes leva sufixo no nome canônico, como "Kaer Morhen (missão)".
- Quando o mesmo elemento aparece com nomes diferentes, vale o nome da forma mais completa. Um idioma só para os nomes: o do jogo.

## Anti-spoiler
- Toda entidade e relação tem pelo menos uma fonte; descrições vêm só do que foi visto, nada de wikis.
- `primeira_vez` permite consultar "o que sei até aqui".
- Não há relação de ordem entre missões (`precede`): a missão seguinte pode ser spoiler.

## Fora do escopo
Decisões e eventos (decisão 006), relações entre facções, atributos de combate de itens, Gwent e cartas, conceitos abstratos do glossário e transcrição de falas.

## Gabarito antigo
O gabarito foi anotado com a 1.1 e não foi alterado: as 7 decisões (e as relações delas) continuam nos arquivos e são ignoradas por `scripts/validar_gabarito.py` e `eval/avaliar.py`. Validação atual: 63 itens, 0 problemas.

## Histórico
- 0.1 (2026-10-02): 7 tipos, 8 relações, rascunho.
- 1.0 (2026-10-08): congelada; estado `disponivel`, chave sem tipo, `evento` e `gera` em reserva.
- 1.1 (2026-10-08): tipo `faccao` e predicado `membro_de` (decisão 002).
- 1.2 (2026-11-23): saem `decisao`, `evento` e `gera`; missão fica (decisão 006).
