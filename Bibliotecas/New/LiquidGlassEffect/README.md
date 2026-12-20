# Liquid Glass Effect (Apple)

- **Categoria:** New
- **Era:** 2025- (iOS 26+)
- **Plataformas:** iOS / macOS / web (simulação) / Expo
- **Tags:** apple,liquid-glass,vidro,expo-glass-effect
- **Status neste banco:** guia-principal

O material de vidro líquido da Apple: superfícies translúcidas que refratam e refletem o conteúdo atrás, reagem ao toque e se fundem quando se aproximam. No React Native, o expo-glass-effect expõe esse material nativo no iOS 26+; fora dele, simula-se com blur.

## Princípios

- Vidro só na camada de controles: barras, botões e folhas flutuam; o conteúdo fica sólido atrás.
- O material dá o corpo: não pintar cor sólida por cima do vidro, usar tint quando precisar.
- Peças próximas se fundem (GlassContainer) como gotas; movimento com mola, nunca corte seco.
- Legibilidade manda: se o fundo atrapalha, trocar regular por clear com escurecimento ou superfície sólida.

## Assinatura visual

- Blur com saturação, highlight especular na borda superior, borda clara de 1px.
- Formas em pílula e cantos bem arredondados, controles flutuantes com margem da borda.
- Tint colorido leve para ação primária; vidro neutro para o resto.
- Na web/Android: backdrop-filter blur + saturate + borda luminosa simula o material.

## Quando usar

barras de navegação, tab bars, botões flutuantes, folhas e menus sobre conteúdo rico (foto, mapa, jogo).

## Quando evitar

texto longo sobre vidro, muitas camadas de vidro empilhadas, Android sem fallback de blur pensado.

## Como pedir para um agente

> Use a biblioteca `New/LiquidGlassEffect` do DesignSchool. Leia este README e
> `Guias/como-pedir-para-um-agente.md`, aplique os princípios e a assinatura
> visual acima, e não misture com outro estilo sem me avisar. No fim, liste
> o que foi aplicado de cada princípio.

## Fonte oficial / referência

- [Apple: Liquid Glass (Human Interface Guidelines)](https://developer.apple.com/design/human-interface-guidelines/materials)

> Marcas, nomes e materiais de terceiros pertencem aos seus donos. Este guia
> ensina princípios e referência fontes oficiais; não redistribui assets,
> fontes ou ícones proprietários. Ver `Referencias/licencas-e-marcas.md`.
