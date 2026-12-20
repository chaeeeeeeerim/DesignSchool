# Componentes — Minimalista

![Prancha de referência de Minimalista](../../../Imagens/referencia/minimalista.png)

Receitas com os valores desta biblioteca. Tokens completos em
[`tokens.json`](tokens.json); código pronto em
[`Componentes/codigo/`](../../../Componentes/codigo/).

## Botão primário

- Altura 48px (mínimo 44px), padding lateral 24px, raio 8px.
- Fundo `#111111`, texto `#FFFFFF`, fonte Inter 16px peso 700.
- Estado pressionado: escurecer 8% e escala 0.98 em 120ms.
- Foco de teclado: anel de 2px em `#767676` com 2px de respiro.
- Desabilitado: opacidade 0.45, sem sombra, cursor padrão.

```css
.botao-minimalista {
  height: 48px; padding: 0 24px; border: 0; border-radius: 8px;
  background: #111111; color: #FFFFFF;
  font: 700 16px "Inter", system-ui, sans-serif;
  transition: transform 120ms ease, filter 120ms ease;
}
.botao-minimalista:active { transform: scale(0.98); filter: brightness(0.92); }
.botao-minimalista:focus-visible { outline: 2px solid #767676; outline-offset: 2px; }
```

## Card

- Superfície `#FFFFFF` sobre fundo `#FFFFFF`, raio 8px, padding 20px.
- Título 20px peso 700 em `#111111`; apoio 14px com 70% de opacidade.
- Sombra suave e larga (nunca preta dura, salvo estilo que pede sombra dura).
- Card inteiro clicável quando leva a um destino; alvo mínimo 44px.

## Navegação

- Barra inferior flutuante no celular ou lateral fixa no desktop.
- Item ativo em `#111111` com rótulo visível; inativos em `#111111` a 60%.
- Ícone desenhado de `Icones/svg/` (24px, traço 1.8) + rótulo 12px.
- Nunca só ícone sem rótulo em navegação principal.

## Campo de busca / formulário

- Altura 48px, raio 8px, fundo `#FFFFFF`, borda 1px a 15% de `#111111`.
- Rótulo acima do campo, ajuda abaixo, erro em texto + cor (nunca só cor).
- Foco: borda `#111111` de 2px. Placeholder nunca substitui o rótulo.

## Chip / filtro

- Altura 36px, raio 999px, fundo `#111111` a 12%, texto `#111111`.
- Selecionado: fundo `#111111` cheio e texto branco.

## Estados obrigatórios de todo componente

Normal, pressionado, foco de teclado, desabilitado e, quando houver
conteúdo assíncrono, carregando (skeleton), vazio e erro com ação de tentar
de novo. Som de interface opcional em `Sons/` (clique, pop, sucesso).
