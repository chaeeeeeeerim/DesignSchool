# Apple Design - guia de aplicação

## Hierarquia de decisão

1. Existe controle do sistema para isso? Use o controle do sistema.
2. A tela e de conteúdo ou de controle? Conteúdo sólido e legível; controle
   pode usar material translúcido (e Liquid Glass no iOS 26+).
3. O gesto e o padrão da plataforma? Não invente gesto novo para ação comum.

## Medidas de partida

- Margem lateral: 16pt (compacto) a 20pt (regular).
- Alvo de toque mínimo: 44x44pt.
- Listas: célula com título, subtítulo opcional e acessório a direita;
  agrupadas com cabeçalho em caixa alta pequena e rodapé explicativo.
- Barra de navegação: título grande que encolhe ao rolar, ações a direita.
- Tab bar: 3 a 5 destinos, ícone + rótulo, estado selecionado evidente.

## Cor e tipografia

- Use cores semânticas (label, secondaryLabel, systemBackground,
  secondarySystemBackground, separator, tint) para claro/escuro funcionarem
  sem retrabalho.
- SF Pro no texto, SF Rounded quando o clima pede maciez; respeite Dynamic
  Type testando nos tamanhos extremos.
- Um único tint de ação por app; cor de sistema para sucesso, aviso e erro.

## Erros comuns de agente

- Copiar a aparência iOS em Android (ou o contrário) sem adaptar navegação.
- Vidro e blur sobre texto longo.
- Ícone desenhado a mão onde existe SF Symbol equivalente.
- Botão primário competindo com três outros botões do mesmo peso.
