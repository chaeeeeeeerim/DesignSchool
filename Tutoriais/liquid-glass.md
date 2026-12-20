# Tutorial — Liquid Glass Effect

![Prancha de referência](../Imagens/referencia/liquid-glass.png)

Biblioteca: [`Bibliotecas/New/LiquidGlassEffect/`](../Bibliotecas/New/LiquidGlassEffect/) ·
Tokens: [`tokens.json`](../Bibliotecas/New/LiquidGlassEffect/tokens.json) ·
Componentes: [`componentes.md`](../Bibliotecas/New/LiquidGlassEffect/componentes.md) ·
Referências e fóruns: [`referencias.md`](../Bibliotecas/New/LiquidGlassEffect/referencias.md)

## Receita do vidro (web/Android, simulação)

1. Fundo rico atrás (foto, gradiente mesh de `Materiais/texturas/`).
2. Controle flutuante com margem da borda, raio de pílula ou 28px+.
3. `backdrop-filter: blur(18px) saturate(180%)`, preenchimento branco
   a 18–28%, borda 1px branca a 45%, highlight interno no topo,
   sombra larga e suave.
4. Tint colorido só na ação primária; o resto do vidro é neutro.
5. Peças vizinhas se fundem ao aproximar; movimento com mola
   (transform/opacity), nunca animar a opacidade do vidro.
6. `prefers-reduced-transparency`: trocar por superfície sólida.

```css
.vidro {
  border-radius: 999px;
  background: rgb(255 255 255 / 0.22);
  backdrop-filter: blur(18px) saturate(180%);
  border: 1px solid rgb(255 255 255 / 0.45);
  box-shadow: inset 0 1px 0 rgb(255 255 255 / 0.65),
              0 12px 32px rgb(20 20 40 / 0.18);
}
```

## No iOS 26+ / Expo (vidro de verdade)

1. `npx expo install expo-glass-effect expo-blur`.
2. Cheque `isLiquidGlassAvailable()` e `isGlassEffectAPIAvailable()`.
3. `GlassView` sem `backgroundColor` sólido por cima; tint pela prop.
4. Agrupe com `GlassContainer` para as peças se fundirem.
5. Fora do iOS 26: `BlurView` como reserva (Android/web).
6. Exemplo completo em `Exemplos/expo-glass-effect/`.

## Erros que denunciam a cópia

- Vidro em card de conteúdo e texto longo sobre blur.
- Borda cinza de 1px sem highlight (vira só transparência).
- Muitas camadas de vidro empilhadas; legibilidade morre.

## Conferência final

- [ ] Medidas conferidas contra a prancha e a fonte oficial.
- [ ] Estados completos (pressionado, foco, desabilitado, vazio, erro).
- [ ] Contraste ≥ 4.5:1 e alvo de toque ≥ 44px.
- [ ] Nenhum asset proprietário redistribuído; fonte aberta dos arquivos.
