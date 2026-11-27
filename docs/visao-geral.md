# GameMind em linguagem simples

O que o aplicativo faz, como faz e o que esperar dele, sem código. Detalhe técnico: `docs/arquitetura.md`.

## 1. A ideia
Em jogos longos, o jogador esquece quem é quem e o que aconteceu entre uma sessão e outra. Diários do jogo e wikis não ajudam: não sabem o que **você** viu e podem dar spoiler.

O GameMind lê as capturas de tela e os clipes que o próprio jogador grava e monta sozinho um **caderno da partida** no **Obsidian**: uma nota por personagem, lugar, facção, criatura e item, ligadas entre si, mais um quadro do mundo. Como só usa o que apareceu na tela, **não revela nada que o jogador ainda não viu**. Funciona com qualquer jogo, sem preparo.

## 2. Passo a passo
1. **Capturas.** O jogador adiciona o jogo e indica as pastas onde as capturas e os clipes são gravados. Só arquivos novos são lidos; a pasta pode ser acompanhada para ler sozinho o que chegar.
2. **Ler a tela (OCR).** A tela inteira e três recortes genéricos (legenda embaixo, objetivo no alto à direita, avisos no alto à esquerda), ampliados e clareados. Dos clipes, um quadro a cada 2 segundos. Com o modelo de imagem do Ollama, o app aprende uma vez onde ficam esses textos naquele jogo.
3. **Aprender os nomes.** Um dicionário montado do próprio texto: quem fala nas legendas ("Nome: fala"), nomes que se repetem, o contexto ("para X", "tropas de X"). Ninguém escreve lista.
4. **IA (opcional).** Recebe só o texto lido e acha o que o dicionário não alcança (criaturas, itens) e ligações entre as coisas.
5. **Conferir.** Tudo o que a IA sugere precisa ter tipo válido, ligação permitida e **o nome escrito na tela**.
6. **Montar o caderno.** Nomes repetidos viram um só, cada entidade vira nota, e a IA (se houver) resume cada uma.

## 3. O aplicativo
- **Biblioteca:** um cartão por jogo e **+ Adicionar jogo**, que abre um assistente (nome, pastas, usar IA, qual IA).
- **Página do jogo:** **Iniciar leitura**, **Acompanhar pasta**, **Abrir no Obsidian**; ao lado da captura em leitura, as abas **Notas** e **Conversar com a IA** (responde só com o que foi lido, citando as capturas).
- Cada jogo fica em `jogos/<nome do jogo>/`, ao lado do programa. Apagar um jogo não apaga as capturas.

## 4. Modos
| Modo | O que faz | O que exige |
|---|---|---|
| Só OCR | personagens, lugares e facções | só o processador |
| IA local média (Qwen2.5 7B, Ollama) | + criaturas, itens, ligações e resumos; melhor resultado sem nada sair do computador | placa de vídeo com ~5 GB livres |
| IA local pequena (3B) | o mesmo, com menos acerto nas ligações | ~2 GB livres |
| Claude pelo login da assinatura | o mesmo, pela nuvem; desconta da cota do plano | assinatura Pro/Max e internet |

A IA nunca recebe imagens, só o texto lido. Configuração do Claude: `docs/ia-publica.md`.

## 5. Quanto acerta hoje
Teste geral de 2026-10-10: 133 mídias (97 screenshots e 36 clipes) de The Witcher 3, comparadas com a resposta conferida à mão (`docs/gabarito.md`), com a ontologia 1.2 (sem decisões). De cada 100 entidades das telas:

| | Só OCR | OCR + IA local |
|---|---|---|
| Entidades achadas | 31 | 63 |
| Acerto entre as apontadas | 63 | 60 |
| Ligações achadas | 0 | 13 |
| Entidades no caderno | 31 | 120 |

- A IA dobra o que se acha, sobretudo personagens e criaturas, mas também aponta mais coisas erradas.
- **Missões:** nenhuma das 29 do gabarito foi achada nesse teste. **Decisões e eventos** saíram do projeto: não há como reconhecê-los pelo texto (decisão 006).
- Quebra por tipo e reservas: `docs/arquitetura.md`, seção 10.

**Leitura de 2026-11-22 (capturas novas, sem gabarito):** 120 mídias (83 screenshots e 37 clipes). O app aprendeu sozinho onde fica a legenda nesse jogo (5 capturas, 55 s) e montou um caderno com 107 entidades e 17 ligações. O Ollama caiu uma vez no meio; a rodada seguinte continuou de onde parou. 5 das 120 respostas da IA se perderam porque eram longas demais (sobretudo de clipes). A IA reconheceu as missões pelos avisos do próprio jogo ("MISSÃO ATUALIZADA!", "Contrato: …"): das 5 missões visíveis, 4 entraram no caderno, mas só 1 como missão; as outras ficaram como personagem, criatura ou item. Esse é o próximo ajuste (`docs/proximos-passos.md`).

## 6. Custo e recursos
- **Tempo** (133 mídias, Ryzen 5 5500 + RX 7600): só OCR, 19 min, quase tudo em clipes (cada clipe leva ~metade da duração); com a IA local, mais 16 min (~7 s por mídia). As rodadas seguintes só leem o que é novo, e tudo roda depois da sessão de jogo.
- **Processador:** o OCR usa só a CPU (4 processos).
- **Placa de vídeo:** a IA média ocupa ~4,5 GB, a pequena ~2 GB. Numa placa de 8 GB sobra pouco para jogar junto, por isso o processamento é depois. Na máquina de teste (Ryzen 5 5500, 16 GB, RX 7600 8 GB, Windows 11), o Ollama usa a GPU via ROCm sem ajuste.
- **Disco:** as capturas não são copiadas; cada miniatura do caderno tem dezenas de KB.
- **Custo:** nenhum modo cobra por uso. Cada mídia leva à IA ~1.700 tokens de entrada e ~210 de saída (média do teste geral), o que no Claude conta na cota do plano.
- **Instalar à parte:** Tesseract (com o idioma do jogo), FFmpeg (para clipes) e, para a IA local, o Ollama.

## 7. Limites
- Medido em um jogo só, num gabarito pequeno e com regras ajustadas no mesmo material: os números provavelmente são otimistas.
- Missões entram com o tipo instável e as ligações ainda são poucas e às vezes erradas; decisões e eventos estão fora do escopo.
- Interfaces fora do padrão podem escapar dos recortes genéricos.
- O Claude ainda não foi comparado com a IA local, e não houve teste com jogadores.
