# Google Design (Material) - guia de aplicação

## Tokens antes de telas

Defina a cor semente e derive os papéis: primary, onPrimary,
primaryContainer, surface, surfaceVariant, outline, error. Tela nenhuma usa
cor fora dos papéis. O mesmo vale para forma (raios por componente),
tipografia (escala display/headline/title/body/label) e elevação.

## Componentes-assinatura

- Navigation bar (mobile) ou navigation rail (tablet/desktop) com indicador
  em pílula no destino ativo.
- FAB para a ação principal da tela, um só, com ícone claro.
- Cards preenchidos, delineados ou elevados - um tipo por contexto.
- Chips para filtro e escolha rápida; dialogs curtos com ação destrutiva
  nomeada pelo verbo (Excluir, não OK).

## Movimento

Entrada com desaceleracao, saída acelerando, transformação de container
quando um card vira tela. Durações curtas (150-300ms) e easing padrão do
Material, sem bounce em produto sério.

## Erros comuns de agente

- Componente Material com cor solta fora dos tokens.
- FAB decorativo sem ação principal real.
- Sombra pesada estilo Material 1 em tela Material 3.
- Ícone de outro sistema misturado com Material Symbols.
