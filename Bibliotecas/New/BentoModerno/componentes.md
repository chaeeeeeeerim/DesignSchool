# Componentes — Bento Moderno

![Prancha de referência de Bento Moderno](../../../Imagens/referencia/bento-grid.png)

Receitas com os valores desta biblioteca. Tokens completos em
[`tokens.json`](tokens.json); código pronto em
[`Componentes/codigo/`](../../../Componentes/codigo/).

## Botão primário

- Altura 48px (mínimo 44px), padding lateral 24px, raio 24px.
- Fundo `#FF2D78`, texto `#FFFFFF`, fonte Inter 16px peso 700.
- Estado pressionado: escurecer 8% e escala 0.98 em 120ms.
- Foco de teclado: anel de 2px em `#2563EB` com 2px de respiro.
- Desabilitado: opacidade 0.45, sem sombra, cursor padrão.

```css
.botao-bentomoderno {
  height: 48px; padding: 0 24px; border: 0; border-radius: 24px;
  background: #FF2D78; color: #FFFFFF;
  font: 700 16px "Inter", system-ui, sans-serif;
  transition: transform 120ms ease, filter 120ms ease;
}
.botao-bentomoderno:active { transform: scale(0.98); filter: brightness(0.92); }
.botao-bentomoderno:focus-visible { outline: 2px solid #2563EB; outline-offset: 2px; }
```

## Card

- Superfície `#FFFFFF` sobre fundo `#F4F4F5`, raio 24px, padding 20px.
- Título 20px peso 700 em `#18181B`; apoio 14px com 70% de opacidade.
- Sombra suave e larga (nunca preta dura, salvo estilo que pede sombra dura).
- Card inteiro clicável quando leva a um destino; alvo mínimo 44px.

## Navegação

- Barra inferior flutuante no celular ou lateral fixa no desktop.
- Item ativo em `#FF2D78` com rótulo visível; inativos em `#18181B` a 60%.
- Ícone desenhado de `Icones/svg/` (24px, traço 1.8) + rótulo 12px.
- Nunca só ícone sem rótulo em navegação principal.

## Campo de busca / formulário

- Altura 48px, raio 24px, fundo `#FFFFFF`, borda 1px a 15% de `#18181B`.
- Rótulo acima do campo, ajuda abaixo, erro em texto + cor (nunca só cor).
- Foco: borda `#FF2D78` de 2px. Placeholder nunca substitui o rótulo.

## Chip / filtro

- Altura 36px, raio 999px, fundo `#FF2D78` a 12%, texto `#18181B`.
- Selecionado: fundo `#FF2D78` cheio e texto branco.

## Estados obrigatórios de todo componente

Normal, pressionado, foco de teclado, desabilitado e, quando houver
conteúdo assíncrono, carregando (skeleton), vazio e erro com ação de tentar
de novo. Som de interface opcional em `Sons/` (clique, pop, sucesso).
