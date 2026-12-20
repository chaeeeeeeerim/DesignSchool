# Tutorial passo a passo — recriar Liquid Glass Effect (Apple)

![Prancha de referência de Liquid Glass Effect (Apple)](../../../Imagens/referencia/liquid-glass.png)

Objetivo: uma tela fiel ao estilo, medida e conferida, sem asset de
terceiros. Tempo estimado: 40–90 minutos na primeira vez.

## Antes de começar

1. Leia o [`README.md`](README.md) desta biblioteca inteiro.
2. Abra [`tokens.json`](tokens.json) e copie as cores para o seu projeto.
3. Instale a fonte aberta `Inter-Variavel.ttf` de `Fontes/arquivos/` (licença
   junto do arquivo) ou use a família do sistema indicada nos tokens.
4. Separe ícones de `Icones/svg/`; nada de emoji de teclado na UI.

## Passo 1 — Fundo e superfície

1. Fundo da tela em `#FFD6E8`.
2. Superfícies (cards, folhas) em `#FFFFFF`, raio 999px, padding 20px.
3. Margem lateral da tela: 20px no celular, 32px no desktop.

## Passo 2 — Tipografia

1. Família: Inter. Escala 12/14/16/20/28/40.
2. Título da tela 28–40px peso 800; corpo 16px peso 400–500.
3. Altura de linha 1.25 em título, 1.5 em texto corrido.

## Passo 3 — Princípios que mandam na tela

1. Vidro só na camada de controles: barras, botões e folhas flutuam; o conteúdo fica sólido atrás.
2. O material dá o corpo: não pintar cor sólida por cima do vidro, usar tint quando precisar.
3. Peças próximas se fundem (GlassContainer) como gotas; movimento com mola, nunca corte seco.
4. Legibilidade manda: se o fundo atrapalha, trocar regular por clear com escurecimento ou superfície sólida.

## Passo 4 — Assinatura visual

1. Blur com saturação, highlight especular na borda superior, borda clara de 1px.
2. Formas em pílula e cantos bem arredondados, controles flutuantes com margem da borda.
3. Tint colorido leve para ação primária; vidro neutro para o resto.
4. Na web/Android: backdrop-filter blur + saturate + borda luminosa simula o material.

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
