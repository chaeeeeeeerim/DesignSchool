# Tokens de design

Token e decisão nomeada: em vez de espalhar `#FF2D78` e `16px` pela tela,
nomeia-se o papel (`cor.acao`, `espaco.m`, `raio.pilula`) e muda-se num
lugar só. Toda biblioteca profissional funciona assim; as outras também
ganham com isso.

## Grupos mínimos

- **Cor por papel**: fundo, superfície, texto, textoSecundario, ação,
  sobreAcao, erro, sucesso, borda.
- **Espaçamento**: escala curta (4, 8, 12, 16, 24, 32) usada sem exceção.
- **Raio**: pequeno, medio, grande, pílula - por tipo de componente.
- **Tipografia**: família, tamanhos da escala, pesos, altura de linha.
- **Elevacao/material**: sombra ou translucidez por camada.
- **Movimento**: durações e curvas padrão (ver `../Animacoes/`).

Exemplo pronto em `exemplo-tokens.json`. Bibliotecas com tokens próprios
guardam o arquivo dentro da pasta delas (ex.:
`Bibliotecas/New/LiquidGlassEffect/tokens.json`).
