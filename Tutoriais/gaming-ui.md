# Tutorial — Gaming UI · HUD

![Prancha de referência](../Imagens/referencia/gaming-ui.png)

Biblioteca: [`Bibliotecas/General/GamingUI/`](../Bibliotecas/General/GamingUI/) ·
Tokens: [`tokens.json`](../Bibliotecas/General/GamingUI/tokens.json) ·
Componentes: [`componentes.md`](../Bibliotecas/General/GamingUI/componentes.md) ·
Referências e fóruns: [`referencias.md`](../Bibliotecas/General/GamingUI/referencias.md)

## Receita

1. HUD nas bordas, centro livre: vida/energia canto inferior, mapa superior.
2. Barras com número junto; cor muda por limiar (verde→amarelo→vermelho).
3. Habilidade com cooldown radial e tecla desenhada no botão.
4. Dano/feedback em menos de 100ms: flash, número subindo, som curto
   (`Sons/glitch.wav`, `Sons/nivel.wav`).
5. Legível sobre qualquer cenário: contorno escuro ou placa translúcida.

## Conferência final

- [ ] Medidas conferidas contra a prancha e a fonte oficial.
- [ ] Estados completos (pressionado, foco, desabilitado, vazio, erro).
- [ ] Contraste ≥ 4.5:1 e alvo de toque ≥ 44px.
- [ ] Nenhum asset proprietário redistribuído; fonte aberta dos arquivos.
