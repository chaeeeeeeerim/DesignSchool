# Tutorial — Old Roblox Design

![Prancha de referência](../Imagens/referencia/old-roblox.png)

Biblioteca: [`Bibliotecas/Old/OldRoblox/`](../Bibliotecas/Old/OldRoblox/) ·
Tokens: [`tokens.json`](../Bibliotecas/Old/OldRoblox/tokens.json) ·
Componentes: [`componentes.md`](../Bibliotecas/Old/OldRoblox/componentes.md) ·
Referências e fóruns: [`referencias.md`](../Bibliotecas/Old/OldRoblox/referencias.md)

## Receita do plástico clássico

1. Janela: fundo cinza `#A3A2A5`, borda escura de 2px, título em faixa
   azul `#0D69AC` ou cinza escuro, texto branco grosso.
2. Botão: gradiente vertical claro→escuro da mesma cor, borda 1px
   escura, highlight de 1px no topo (bevel), raio 4px.
3. Texto: Arial Bold/Arimo Bold, branco com sombra preta deslocada
   1–2px (TextStroke ou sombra), nunca fino.
4. Cores primárias chapadas: azul, verde `#02B757`, vermelho, amarelo.
5. Textura de studs no mundo e em fundos de menu (`Materiais/texturas/
   studs-classicos.png`).

## No Roblox Studio (Luau)

1. `ScreenGui` → `Frame` com `UICorner` raio 4 e `UIStroke` escuro.
2. `UIGradient` vertical no botão: cor clara em cima, escura embaixo.
3. `TextLabel` com `Font = ArialBold`, `TextStrokeTransparency = 0.4`.
4. Som de clique clássico: `Sons/clique.wav` como referência de timbre.
5. Código pronto em `Componentes/codigo/luau/Componentes.lua`.

## Erros que denunciam a cópia

- Raio grande e vidro fosco (isso é Roblox atual, não clássico).
- Fonte fina sem contorno sobre o mundo 3D.
- Gradiente diagonal colorido; o clássico é vertical e monocromático.

## Conferência final

- [ ] Medidas conferidas contra a prancha e a fonte oficial.
- [ ] Estados completos (pressionado, foco, desabilitado, vazio, erro).
- [ ] Contraste ≥ 4.5:1 e alvo de toque ≥ 44px.
- [ ] Nenhum asset proprietário redistribuído; fonte aberta dos arquivos.
