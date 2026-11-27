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
Execução de 2026-11-22 pela janela: The Witcher 3, IA local (Qwen2.5 7B), 120 mídias (83 screenshots e 37 clipes). Medida em 2026-11-27 nas 56 mídias que têm a resposta conferida à mão (`docs/gabarito.md`), com a ontologia 1.2. De cada 100:

| | OCR + IA local |
|---|---|
| Entidades do gabarito achadas | 72 |
| Acerto entre as entidades apontadas | 65 |
| Ligações do gabarito achadas | 7 |
| Acerto entre as ligações apontadas | 17 |

- Personagens quase todos achados (97 de 104), criaturas bem (13 de 16), lugares e facções em dois terços, itens pela metade.
- **Missões:** 1 de 25. A IA reconhece as missões pelos avisos do próprio jogo ("MISSÃO ATUALIZADA!", "Contrato: …"), mas o tipo sai errado (personagem, criatura ou item); é o próximo ajuste (`docs/proximos-passos.md`). **Decisões e eventos** saíram do projeto (decisão 006).
- **Ligações:** ainda poucas e muitas erradas.
- Na execução, o app aprendeu sozinho onde fica a legenda (5 capturas, 55 s) e montou um caderno com 107 entidades e 17 ligações. 5 das 120 respostas da IA se perderam por serem longas demais.
- Ainda sem medida atual só com OCR. Quebra por tipo e reservas: `docs/arquitetura.md`, seção 10.

## 6. Custo e recursos
- **Tempo** (execução de 2026-11-22, Ryzen 5 5500 + RX 7600): OCR ~2,7 s por screenshot e ~32 s por clipe; IA local ~6,5 s por screenshot e ~10 s por clipe. As rodadas seguintes só leem o que é novo, e tudo roda depois da sessão de jogo.
- **Processador:** o OCR usa só a CPU (4 processos).
- **Placa de vídeo:** a IA média ocupa ~4,5 GB, a pequena ~2 GB. Numa placa de 8 GB sobra pouco para jogar junto, por isso o processamento é depois. Na máquina de teste (Ryzen 5 5500, 16 GB, RX 7600 8 GB, Windows 11), o Ollama usa a GPU via ROCm sem ajuste.
- **Disco:** as capturas não são copiadas; cada miniatura do caderno tem dezenas de KB.
- **Custo:** nenhum modo cobra por uso. Cada mídia leva à IA ~1.760 tokens de entrada e ~230 de saída (média da execução de 2026-11-22), o que no Claude conta na cota do plano.
- **Instalar à parte:** Tesseract (com o idioma do jogo), FFmpeg (para clipes) e, para a IA local, o Ollama.

## 7. Limites
- Medido em um jogo só, num gabarito pequeno e com regras ajustadas no mesmo material: os números provavelmente são otimistas.
- Missões entram com o tipo instável e as ligações ainda são poucas e às vezes erradas; decisões e eventos estão fora do escopo.
- Interfaces fora do padrão podem escapar dos recortes genéricos.
- O Claude ainda não foi comparado com a IA local, e não houve teste com jogadores.
