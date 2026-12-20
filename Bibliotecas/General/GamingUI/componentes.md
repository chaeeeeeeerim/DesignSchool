# Componentes — Gaming UI (interface de jogos)

![Prancha de referência de Gaming UI (interface de jogos)](../../../Imagens/referencia/gaming-ui.png)

Receitas com os valores desta biblioteca. Tokens completos em
[`tokens.json`](tokens.json); código pronto em
[`Componentes/codigo/`](../../../Componentes/codigo/).

## Botão primário

- Altura 48px (mínimo 44px), padding lateral 24px, raio 10px.
- Fundo `#00E5FF`, texto `#FFFFFF`, fonte Space Grotesk 16px peso 700.
- Estado pressionado: escurecer 8% e escala 0.98 em 120ms.
- Foco de teclado: anel de 2px em `#FF3860` com 2px de respiro.
- Desabilitado: opacidade 0.45, sem sombra, cursor padrão.

```css
.botao-gamingui {
  height: 48px; padding: 0 24px; border: 0; border-radius: 10px;
  background: #00E5FF; color: #FFFFFF;
  font: 700 16px "Space Grotesk", system-ui, sans-serif;
  transition: transform 120ms ease, filter 120ms ease;
}
.botao-gamingui:active { transform: scale(0.98); filter: brightness(0.92); }
.botao-gamingui:focus-visible { outline: 2px solid #FF3860; outline-offset: 2px; }
```

## Card

- Superfície `#141B3D` sobre fundo `#0B1026`, raio 10px, padding 20px.
- Título 20px peso 700 em `#FFFFFF`; apoio 14px com 70% de opacidade.
- Sombra suave e larga (nunca preta dura, salvo estilo que pede sombra dura).
- Card inteiro clicável quando leva a um destino; alvo mínimo 44px.

## Navegação

- Barra inferior flutuante no celular ou lateral fixa no desktop.
- Item ativo em `#00E5FF` com rótulo visível; inativos em `#FFFFFF` a 60%.
- Ícone desenhado de `Icones/svg/` (24px, traço 1.8) + rótulo 12px.
- Nunca só ícone sem rótulo em navegação principal.

## Campo de busca / formulário

- Altura 48px, raio 10px, fundo `#141B3D`, borda 1px a 15% de `#FFFFFF`.
- Rótulo acima do campo, ajuda abaixo, erro em texto + cor (nunca só cor).
- Foco: borda `#00E5FF` de 2px. Placeholder nunca substitui o rótulo.

## Chip / filtro

- Altura 36px, raio 999px, fundo `#00E5FF` a 12%, texto `#FFFFFF`.
- Selecionado: fundo `#00E5FF` cheio e texto branco.

## Estados obrigatórios de todo componente

Normal, pressionado, foco de teclado, desabilitado e, quando houver
conteúdo assíncrono, carregando (skeleton), vazio e erro com ação de tentar
de novo. Som de interface opcional em `Sons/` (clique, pop, sucesso).
