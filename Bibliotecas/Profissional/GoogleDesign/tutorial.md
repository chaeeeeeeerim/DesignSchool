# Tutorial passo a passo — recriar Google Design (Material Design)

![Prancha de referência de Google Design (Material Design)](../../../Imagens/referencia/google-design.png)

Objetivo: uma tela fiel ao estilo, medida e conferida, sem asset de
terceiros. Tempo estimado: 40–90 minutos na primeira vez.

## Antes de começar

1. Leia o [`README.md`](README.md) desta biblioteca inteiro.
2. Abra [`tokens.json`](tokens.json) e copie as cores para o seu projeto.
3. Instale a fonte aberta `Roboto-Variavel.ttf` de `Fontes/arquivos/` (licença
   junto do arquivo) ou use a família do sistema indicada nos tokens.
4. Separe ícones de `Icones/svg/`; nada de emoji de teclado na UI.

## Passo 1 — Fundo e superfície

1. Fundo da tela em `#FEF7FF`.
2. Superfícies (cards, folhas) em `#FFFFFF`, raio 24px, padding 20px.
3. Margem lateral da tela: 20px no celular, 32px no desktop.

## Passo 2 — Tipografia

1. Família: Roboto. Escala 12/14/16/20/28/40.
2. Título da tela 28–40px peso 800; corpo 16px peso 400–500.
3. Altura de linha 1.25 em título, 1.5 em texto corrido.

## Passo 3 — Princípios que mandam na tela

1. Sistema antes da tela: tokens de cor, tipo, forma e elevação decidem o resto.
2. Cor com papel semântico e contraste garantido por construção.
3. Movimento padrão de entrada, saída e transformação entre estados.

## Passo 4 — Assinatura visual

1. Paleta tonal a partir de cor semente, superfícies em camadas tonais.
2. Roboto, escala de display a label, ícones Material Symbols.
3. Componentes: navigation bar, FAB, cards, chips, dialogs com especificacao completa.
4. Forma: cantos de 4 a 28dp conforme o componente.

## Passo 5 — Componentes na ordem

1. Botão primário e secundário ([`componentes.md`](componentes.md)).
2. Card principal com o conteúdo mais importante.
3. Lista ou grade com o restante, respiro de 12–16px entre itens.
4. Navegação por último, sempre alcançável com o polegar.
5. Estados: pressionado, foco, desabilitado, carregando, vazio, erro.

## Passo 6 — Movimento e som

1. Transições de 150–250ms com `cubic-bezier(0.2, 0, 0, 1)`.
2. Só `transform` e `opacity`; respeitar `prefers-reduced-motion`.
3. Sons curtos de `Sons/` só em ação confirmada (pop, sucesso).

## Passo 7 — Conferência final

- [ ] Contraste do texto principal ≥ 4.5:1 sobre o fundo real.
- [ ] Todo alvo de toque ≥ 44px.
- [ ] Tela funciona em 360px e em desktop sem cortar conteúdo.
- [ ] Nenhum asset, fonte ou ícone proprietário redistribuído.
- [ ] Comparou com a prancha de referência e com a fonte oficial em
      [`referencias.md`](referencias.md).
