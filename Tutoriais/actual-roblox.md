# Tutorial — Actual Roblox Design

![Prancha de referência](../Imagens/referencia/actual-roblox.png)

Biblioteca: [`Bibliotecas/New/ActualRoblox/`](../Bibliotecas/New/ActualRoblox/) ·
Tokens: [`tokens.json`](../Bibliotecas/New/ActualRoblox/tokens.json) ·
Componentes: [`componentes.md`](../Bibliotecas/New/ActualRoblox/componentes.md) ·
Referências e fóruns: [`referencias.md`](../Bibliotecas/New/ActualRoblox/referencias.md)

## Medidas do Roblox atual

1. Fundo quase preto `#121216`; superfície de card `#23232B`, raio 12–18px.
2. Card de experiência: thumbnail 16:9 raio 12px, título 2 linhas,
   metadados pequenos (jogadores, avaliação) em cinza.
3. Filtros em pílulas roláveis; selecionada branca com texto preto.
4. Botão Jogar verde `#00B06F`, grande, raio 12px, ícone play + texto.
5. Barra inferior no celular com 5 destinos e rótulo; busca no topo.
6. HUD dentro da experiência mínimo: vida discreta, menu no canto.

## Ordem de construção

1. Grade de descoberta primeiro: é a tela-assinatura.
2. Página da experiência: mídia, título, Jogar, descrição, servidores.
3. Avatar/inventário com grade de itens e raridade por cor.
4. Estados: carregando com skeleton escuro, vazio, erro de rede.

## Erros que denunciam a cópia

- Fundo claro ou bevel (clássico demais).
- Thumbnail quadrada; o formato é 16:9.
- Botão Jogar pequeno ou azul; ele é o maior alvo da tela.

## Conferência final

- [ ] Medidas conferidas contra a prancha e a fonte oficial.
- [ ] Estados completos (pressionado, foco, desabilitado, vazio, erro).
- [ ] Contraste ≥ 4.5:1 e alvo de toque ≥ 44px.
- [ ] Nenhum asset proprietário redistribuído; fonte aberta dos arquivos.
