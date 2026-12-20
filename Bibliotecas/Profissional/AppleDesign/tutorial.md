# Tutorial passo a passo — recriar Apple Design (Human Interface Guidelines)

![Prancha de referência de Apple Design (Human Interface Guidelines)](../../../Imagens/referencia/apple-design.png)

Objetivo: uma tela fiel ao estilo, medida e conferida, sem asset de
terceiros. Tempo estimado: 40–90 minutos na primeira vez.

## Antes de começar

1. Leia o [`README.md`](README.md) desta biblioteca inteiro.
2. Abra [`tokens.json`](tokens.json) e copie as cores para o seu projeto.
3. Instale a fonte aberta `Inter-Variavel.ttf` de `Fontes/arquivos/` (licença
   junto do arquivo) ou use a família do sistema indicada nos tokens.
4. Separe ícones de `Icones/svg/`; nada de emoji de teclado na UI.

## Passo 1 — Fundo e superfície

1. Fundo da tela em `#F5F5F7`.
2. Superfícies (cards, folhas) em `#FFFFFF`, raio 18px, padding 20px.
3. Margem lateral da tela: 20px no celular, 32px no desktop.

## Passo 2 — Tipografia

1. Família: SF Pro (referência). Escala 12/14/16/20/28/40.
2. Título da tela 28–40px peso 800; corpo 16px peso 400–500.
3. Altura de linha 1.25 em título, 1.5 em texto corrido.

## Passo 3 — Princípios que mandam na tela

1. Clareza: texto legível, ícones precisos, ornamento só com função.
2. Deferência: a interface recua para o conteúdo aparecer.
3. Profundidade: camadas e movimento mostram hierarquia e relação entre telas.
4. Usar o controle do sistema antes de inventar um novo.

## Passo 4 — Assinatura visual

1. SF Pro / SF Rounded, escala tipográfica do sistema, Dynamic Type.
2. Cor semântica (label, secondaryLabel, systemBackground) que adapta claro/escuro.
3. Alvo de toque mínimo de 44pt, margens de 16-20pt, listas agrupadas.
4. Materiais translúcidos e, no iOS 26+, Liquid Glass nos controles.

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
