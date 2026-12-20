# Tutorial passo a passo — recriar AI Interfaces (interfaces de IA)

Objetivo: uma tela fiel ao estilo, medida e conferida, sem asset de
terceiros. Tempo estimado: 40–90 minutos na primeira vez.

## Antes de começar

1. Leia o [`README.md`](README.md) desta biblioteca inteiro.
2. Abra [`tokens.json`](tokens.json) e copie as cores para o seu projeto.
3. Instale a fonte aberta `Inter-Variavel.ttf` de `Fontes/arquivos/` (licença
   junto do arquivo) ou use a família do sistema indicada nos tokens.
4. Separe ícones de `Icones/svg/`; nada de emoji de teclado na UI.

## Passo 1 — Fundo e superfície

1. Fundo da tela em `#0B0B10`.
2. Superfícies (cards, folhas) em `#17171F`, raio 24px, padding 20px.
3. Margem lateral da tela: 20px no celular, 32px no desktop.

## Passo 2 — Tipografia

1. Família: Inter. Escala 12/14/16/20/28/40.
2. Título da tela 28–40px peso 800; corpo 16px peso 400–500.
3. Altura de linha 1.25 em título, 1.5 em texto corrido.

## Passo 3 — Princípios que mandam na tela

1. O prompt é o herói: entrada grande, central e sempre alcançável.
2. Mostrar o trabalho: estados, ferramentas chamadas e progresso, sem fingir instantaneo.
3. Resposta legível como documento: tipografia de leitura, código e tabelas bem tratados.

## Passo 4 — Assinatura visual

1. Superfície neutra, um acento de marca, gradiente contido só em momentos de marca.
2. Bolhas discretas ou texto corrido sem bolha, chips de sugestão em pílula.
3. Indicadores de digitação e brilho sutil no estado de geração.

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
