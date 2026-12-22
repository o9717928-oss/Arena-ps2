# Arena PS2 0.4.0 — Visual Overhaul

## Objetivo
Reformular a apresentação visual do Arena PS2 para uma direção artística original de luta de plataforma 2D: personagens cartunizados com silhuetas fortes, contornos definidos, volumes em cel-shading, animações por quadros, armas legíveis, efeitos de impacto e cenários ilustrados.

Esta versão é experimental e independente. Não altera as versões 0.2.5, 0.3.0 nem a branch principal.

## Prioridade de qualidade
A prioridade é a qualidade visual, aceitando uma redução moderada de desempenho desde que o jogo permaneça estável e responsivo no PS2 real. Otimizações serão aplicadas depois de medir o custo das texturas, transparências, resolução e quantidade de quadros.

## Pipeline visual planejado
1. Arte original de cada personagem em spritesheets com transparência real.
2. Recorte e normalização dos quadros, pivôs consistentes e dimensões adequadas ao GS.
3. Renderizador de sprites com alpha blending, flip horizontal e seleção de quadros por estado.
4. Animações dedicadas para idle, corrida, salto, queda, ataques, esquiva, dano e vitória.
5. Armas e efeitos em camadas independentes para permitir animação e troca durante a partida.
6. Cenários pintados em camadas, com plataformas de leitura clara e composições distintas.
7. Menus e seleção de personagens redesenhados para combinar com a direção artística.

## Personagens
Manter o elenco existente: Nimbo, Torrão, Lily, Brasa e Vesper. Os designs serão originais e preservarão a identidade de cada personagem; não serão cópias de personagens ou arquivos oficiais de Brawlhalla.

## Critérios de validação
- Compilação PS2SDK/ELF bem-sucedida.
- Testes automatizados herdados e novos testes de animação/renderização.
- Verificação de tamanho de texturas e uso de memória.
- Teste em emulador quando disponível.
- Teste no PS2 real pelo usuário antes de considerar a versão estável.

## Estado desta branch
Início da etapa 0.4.0: branch isolada criada a partir de `arena-0.3.0-graphic-update`. Foram geradas artes originais de referência e spritesheets para Nimbo, Torrão, Lily, Brasa e Vesper, além de uma imagem de elenco. As imagens são incluídas no pacote de desenvolvimento; recorte, normalização, pivôs e integração efetiva ao renderizador PS2 ainda estão pendentes. A versão não é declarada pronta até passar pelos testes e pela compilação ELF.
