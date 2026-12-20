# Tutorial — Apple Design

![Prancha de referência](../Imagens/referencia/apple-design.png)

Biblioteca: [`Bibliotecas/Profissional/AppleDesign/`](../Bibliotecas/Profissional/AppleDesign/) ·
Tokens: [`tokens.json`](../Bibliotecas/Profissional/AppleDesign/tokens.json) ·
Componentes: [`componentes.md`](../Bibliotecas/Profissional/AppleDesign/componentes.md) ·
Referências e fóruns: [`referencias.md`](../Bibliotecas/Profissional/AppleDesign/referencias.md)

## Medidas que fazem parecer Apple

1. Margem lateral 20px; título grande 34px peso 700, colapsando para
   17px peso 600 na barra ao rolar.
2. Lista agrupada: fundo `#F2F2F7`, grupo branco raio 10px, separador
   de 0.5px recuado 16px da esquerda.
3. Linha de lista com 44px mínimo, ícone em quadrado colorido 29px
   raio 7px, chevron cinza à direita.
4. Botão primário raio 12–14px, altura 50px, azul `#0071E3` no claro
   e `#0A84FF` no escuro; texto 17px peso 600.
5. Tab bar translúcida com blur; item ativo na cor de acento, rótulo
   10px sempre visível.

## Ordem de construção

1. Esqueleto com navegação do sistema (pilha, abas, folha modal).
2. Conteúdo sólido primeiro; vidro só nos controles flutuantes.
3. Cores semânticas (fundo, secundário, separador, acento) para o
   modo escuro funcionar sem retrabalho.
4. Dynamic Type: teste com a maior fonte do sistema; nada pode cortar.
5. VoiceOver: todo controle com rótulo e estado anunciados.

## Erros que denunciam a cópia

- Botão com raio de pílula em tudo (Apple usa raio moderado no conteúdo).
- Sombra preta dura em card; o sistema usa separação por cor e blur.
- Ícone de teclado/emoji no lugar de símbolo desenhado.
- Alvo de toque menor que 44pt.

## Conferência final

- [ ] Medidas conferidas contra a prancha e a fonte oficial.
- [ ] Estados completos (pressionado, foco, desabilitado, vazio, erro).
- [ ] Contraste ≥ 4.5:1 e alvo de toque ≥ 44px.
- [ ] Nenhum asset proprietário redistribuído; fonte aberta dos arquivos.
