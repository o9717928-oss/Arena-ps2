# Arena PS2 0.3.0 — Graphic Update

## Direção artística
Reformulação cartunesca original inspirada em jogos de luta de plataforma 2D: silhuetas mais legíveis, personagens com proporções expressivas, contornos escuros, volumes em camadas, destaques de cor, armas visíveis, HUD compacto e cenários com paletas próprias.

## Primeira etapa implementada
- Redesenho procedural dos cinco lutadores: Nimbo, Torrão, Lily, Brasa e Vesper.
- Novas silhuetas, cabeças maiores, cabelo/capacetes, olhos, botas, braços, torso em camadas e armas.
- Quatro tratamentos de cenário: Ilha das Brisas, Templo do Eclipse, Forja Rubra e Jardim Celeste.
- Plataformas com contorno, topo iluminado e laterais facetadas.
- HUD mais compacto e nova apresentação de título/menus/seleção.
- Renderização continua usando primitivas GSKit leves; não requer carregar grandes texturas nesta primeira passagem.

## Próximas etapas
- Sistema de spritesheets/texturas e quadros de animação dedicados.
- Animações de idle, corrida, salto, queda, ataques, esquiva, dano e vitória.
- Efeitos de impacto, rastros, partículas e animação visual dos drops de armas.
- Revisão de cada mapa com composição e layouts ainda mais distintos.
- Refinar seleção de personagens e menus após avaliação das prévias.

## Validação
Os testes de lógica e fluxo do projeto-base são executados no host. A compilação PS2 é executada no pipeline PS2SDK. Nenhum teste em hardware real é presumido; depende de validação no console.

## Testes automatizados
A bateria herdada da versão 0.2.5 foi executada sobre o código atualizado: 166 verificações, sem falhas. A compilação final para PS2 será anexada ao pacote desta versão.
