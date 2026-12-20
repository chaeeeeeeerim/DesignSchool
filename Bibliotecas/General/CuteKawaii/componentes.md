# Componentes — Cute / Kawaii Design

![Prancha de referência de Cute / Kawaii Design](../../../Imagens/referencia/cute-kawaii.png)

Receitas com os valores desta biblioteca. Tokens completos em
[`tokens.json`](tokens.json); código pronto em
[`Componentes/codigo/`](../../../Componentes/codigo/).

## Botão primário

- Altura 48px (mínimo 44px), padding lateral 24px, raio 28px.
- Fundo `#FF5C9E`, texto `#FFFFFF`, fonte Nunito 16px peso 700.
- Estado pressionado: escurecer 8% e escala 0.98 em 120ms.
- Foco de teclado: anel de 2px em `#FFB3D1` com 2px de respiro.
- Desabilitado: opacidade 0.45, sem sombra, cursor padrão.

```css
.botao-cutekawaii {
  height: 48px; padding: 0 24px; border: 0; border-radius: 28px;
  background: #FF5C9E; color: #FFFFFF;
  font: 700 16px "Nunito", system-ui, sans-serif;
  transition: transform 120ms ease, filter 120ms ease;
}
.botao-cutekawaii:active { transform: scale(0.98); filter: brightness(0.92); }
.botao-cutekawaii:focus-visible { outline: 2px solid #FFB3D1; outline-offset: 2px; }
```

## Card

- Superfície `#FFFFFF` sobre fundo `#FFF0F6`, raio 28px, padding 20px.
- Título 20px peso 700 em `#7A2E4D`; apoio 14px com 70% de opacidade.
- Sombra suave e larga (nunca preta dura, salvo estilo que pede sombra dura).
- Card inteiro clicável quando leva a um destino; alvo mínimo 44px.

## Navegação

- Barra inferior flutuante no celular ou lateral fixa no desktop.
- Item ativo em `#FF5C9E` com rótulo visível; inativos em `#7A2E4D` a 60%.
- Ícone desenhado de `Icones/svg/` (24px, traço 1.8) + rótulo 12px.
- Nunca só ícone sem rótulo em navegação principal.

## Campo de busca / formulário

- Altura 48px, raio 28px, fundo `#FFFFFF`, borda 1px a 15% de `#7A2E4D`.
- Rótulo acima do campo, ajuda abaixo, erro em texto + cor (nunca só cor).
- Foco: borda `#FF5C9E` de 2px. Placeholder nunca substitui o rótulo.

## Chip / filtro

- Altura 36px, raio 999px, fundo `#FF5C9E` a 12%, texto `#7A2E4D`.
- Selecionado: fundo `#FF5C9E` cheio e texto branco.

## Estados obrigatórios de todo componente

Normal, pressionado, foco de teclado, desabilitado e, quando houver
conteúdo assíncrono, carregando (skeleton), vazio e erro com ação de tentar
de novo. Som de interface opcional em `Sons/` (clique, pop, sucesso).
