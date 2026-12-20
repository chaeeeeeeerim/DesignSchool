# Componentes — Old Google Design (Holo e Material inicial)

Receitas com os valores desta biblioteca. Tokens completos em
[`tokens.json`](tokens.json); código pronto em
[`Componentes/codigo/`](../../../Componentes/codigo/).

## Botão primário

- Altura 48px (mínimo 44px), padding lateral 24px, raio 2px.
- Fundo `#4D90FE`, texto `#FFFFFF`, fonte Arial (referência) 16px peso 700.
- Estado pressionado: escurecer 8% e escala 0.98 em 120ms.
- Foco de teclado: anel de 2px em `#D14836` com 2px de respiro.
- Desabilitado: opacidade 0.45, sem sombra, cursor padrão.

```css
.botao-oldgoogle {
  height: 48px; padding: 0 24px; border: 0; border-radius: 2px;
  background: #4D90FE; color: #FFFFFF;
  font: 700 16px "Arial (referência)", system-ui, sans-serif;
  transition: transform 120ms ease, filter 120ms ease;
}
.botao-oldgoogle:active { transform: scale(0.98); filter: brightness(0.92); }
.botao-oldgoogle:focus-visible { outline: 2px solid #D14836; outline-offset: 2px; }
```

## Card

- Superfície `#F1F1F1` sobre fundo `#FFFFFF`, raio 2px, padding 20px.
- Título 20px peso 700 em `#222222`; apoio 14px com 70% de opacidade.
- Sombra suave e larga (nunca preta dura, salvo estilo que pede sombra dura).
- Card inteiro clicável quando leva a um destino; alvo mínimo 44px.

## Navegação

- Barra inferior flutuante no celular ou lateral fixa no desktop.
- Item ativo em `#4D90FE` com rótulo visível; inativos em `#222222` a 60%.
- Ícone desenhado de `Icones/svg/` (24px, traço 1.8) + rótulo 12px.
- Nunca só ícone sem rótulo em navegação principal.

## Campo de busca / formulário

- Altura 48px, raio 2px, fundo `#F1F1F1`, borda 1px a 15% de `#222222`.
- Rótulo acima do campo, ajuda abaixo, erro em texto + cor (nunca só cor).
- Foco: borda `#4D90FE` de 2px. Placeholder nunca substitui o rótulo.

## Chip / filtro

- Altura 36px, raio 999px, fundo `#4D90FE` a 12%, texto `#222222`.
- Selecionado: fundo `#4D90FE` cheio e texto branco.

## Estados obrigatórios de todo componente

Normal, pressionado, foco de teclado, desabilitado e, quando houver
conteúdo assíncrono, carregando (skeleton), vazio e erro com ação de tentar
de novo. Som de interface opcional em `Sons/` (clique, pop, sucesso).
