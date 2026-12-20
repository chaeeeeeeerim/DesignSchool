# Componentes — Actual Roblox Design (Roblox atual)

![Prancha de referência de Actual Roblox Design (Roblox atual)](../../../Imagens/referencia/actual-roblox.png)

Receitas com os valores desta biblioteca. Tokens completos em
[`tokens.json`](tokens.json); código pronto em
[`Componentes/codigo/`](../../../Componentes/codigo/).

## Botão primário

- Altura 48px (mínimo 44px), padding lateral 24px, raio 18px.
- Fundo `#00B06F`, texto `#FFFFFF`, fonte Montserrat 16px peso 700.
- Estado pressionado: escurecer 8% e escala 0.98 em 120ms.
- Foco de teclado: anel de 2px em `#FFFFFF` com 2px de respiro.
- Desabilitado: opacidade 0.45, sem sombra, cursor padrão.

```css
.botao-actualroblox {
  height: 48px; padding: 0 24px; border: 0; border-radius: 18px;
  background: #00B06F; color: #FFFFFF;
  font: 700 16px "Montserrat", system-ui, sans-serif;
  transition: transform 120ms ease, filter 120ms ease;
}
.botao-actualroblox:active { transform: scale(0.98); filter: brightness(0.92); }
.botao-actualroblox:focus-visible { outline: 2px solid #FFFFFF; outline-offset: 2px; }
```

## Card

- Superfície `#23232B` sobre fundo `#121216`, raio 18px, padding 20px.
- Título 20px peso 700 em `#FFFFFF`; apoio 14px com 70% de opacidade.
- Sombra suave e larga (nunca preta dura, salvo estilo que pede sombra dura).
- Card inteiro clicável quando leva a um destino; alvo mínimo 44px.

## Navegação

- Barra inferior flutuante no celular ou lateral fixa no desktop.
- Item ativo em `#00B06F` com rótulo visível; inativos em `#FFFFFF` a 60%.
- Ícone desenhado de `Icones/svg/` (24px, traço 1.8) + rótulo 12px.
- Nunca só ícone sem rótulo em navegação principal.

## Campo de busca / formulário

- Altura 48px, raio 18px, fundo `#23232B`, borda 1px a 15% de `#FFFFFF`.
- Rótulo acima do campo, ajuda abaixo, erro em texto + cor (nunca só cor).
- Foco: borda `#00B06F` de 2px. Placeholder nunca substitui o rótulo.

## Chip / filtro

- Altura 36px, raio 999px, fundo `#00B06F` a 12%, texto `#FFFFFF`.
- Selecionado: fundo `#00B06F` cheio e texto branco.

## Estados obrigatórios de todo componente

Normal, pressionado, foco de teclado, desabilitado e, quando houver
conteúdo assíncrono, carregando (skeleton), vazio e erro com ação de tentar
de novo. Som de interface opcional em `Sons/` (clique, pop, sucesso).
