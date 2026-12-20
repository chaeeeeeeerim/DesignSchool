# Liquid Glass - guia de aplicação

## Onde o vidro entra (e onde não entra)

Entra: tab bar, barra de ferramentas, botões flutuantes, folhas, menus,
controles sobre foto/mapa/jogo.
Não entra: fundo da tela inteira, texto longo, tabela, formulário denso,
camada sobre camada de vidro.

## Anatomia de uma peça de vidro

1. Blur do fundo com saturação elevada (o fundo continua vivo, não cinza).
2. Preenchimento translúcido claro ou escuro conforme o tema.
3. Borda luminosa de 1px, mais forte no topo (highlight especular).
4. Sombra suave e larga para separar do conteúdo.
5. Raio grande, forma de pílula nos controles.
6. Tint opcional e leve só na ação primária.

## Implementações

- **iOS 26+ nativo (Expo/React Native):** `expo-glass-effect`, componentes
  `GlassView` e `GlassContainer`. Ver `Exemplos/expo-glass-effect/`.
- **Android e web:** não existe o material nativo; simular com blur
  (`expo-blur` no React Native, `backdrop-filter` na web). Ver
  `Exemplos/liquid-glass-web/`.
- **SwiftUI:** modificador `glassEffect` do sistema no iOS 26+.

## Regras que não se quebram

- Não pintar `backgroundColor` sólido sobre o GlassView: mata o material.
- Não animar `opacity` do vidro; animar o estilo do efeito.
- Checar disponibilidade (`isLiquidGlassAvailable()` e
  `isGlassEffectAPIAvailable()`) e desenhar o fallback de proposito.
- Respeitar Reduzir Transparência: superfície sólida quando ligado.
- Contraste do texto calculado sobre o fundo mais claro possível.

## Erros comuns de agente

- Vidro em tudo, inclusive atrás de paragrafo.
- Blur sem saturação (vidro cinza morto).
- Prometer Liquid Glass nativo no Android: la e simulação com blur.
