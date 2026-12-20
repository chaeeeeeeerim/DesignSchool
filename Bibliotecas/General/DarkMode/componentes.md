# Componentes — Dark Mode (tema escuro)

![Prancha de referência de Dark Mode (tema escuro)](../../../Imagens/referencia/dark-mode.png)

Receitas com os valores desta biblioteca. Tokens completos em
[`tokens.json`](tokens.json); código pronto em
[`Componentes/codigo/`](../../../Componentes/codigo/).

## Botão primário

- Altura 48px (mínimo 44px), padding lateral 24px, raio 16px.
- Fundo `#7DD3FC`, texto `#FFFFFF`, fonte Inter 16px peso 700.
- Estado pressionado: escurecer 8% e escala 0.98 em 120ms.
- Foco de teclado: anel de 2px em `#A78BFA` com 2px de respiro.
- Desabilitado: opacidade 0.45, sem sombra, cursor padrão.

```css
.botao-darkmode {
  height: 48px; padding: 0 24px; border: 0; border-radius: 16px;
  background: #7DD3FC; color: #FFFFFF;
  font: 700 16px "Inter", system-ui, sans-serif;
  transition: transform 120ms ease, filter 120ms ease;
}
.botao-darkmode:active { transform: scale(0.98); filter: brightness(0.92); }
.botao-darkmode:focus-visible { outline: 2px solid #A78BFA; outline-offset: 2px; }
```

## Card

- Superfície `#1E1E26` sobre fundo `#0B0B0F`, raio 16px, padding 20px.
- Título 20px peso 700 em `#F5F5F7`; apoio 14px com 70% de opacidade.
- Sombra suave e larga (nunca preta dura, salvo estilo que pede sombra dura).
- Card inteiro clicável quando leva a um destino; alvo mínimo 44px.

## Navegação

- Barra inferior flutuante no celular ou lateral fixa no desktop.
- Item ativo em `#7DD3FC` com rótulo visível; inativos em `#F5F5F7` a 60%.
- Ícone desenhado de `Icones/svg/` (24px, traço 1.8) + rótulo 12px.
- Nunca só ícone sem rótulo em navegação principal.

## Campo de busca / formulário

- Altura 48px, raio 16px, fundo `#1E1E26`, borda 1px a 15% de `#F5F5F7`.
- Rótulo acima do campo, ajuda abaixo, erro em texto + cor (nunca só cor).
- Foco: borda `#7DD3FC` de 2px. Placeholder nunca substitui o rótulo.

## Chip / filtro

- Altura 36px, raio 999px, fundo `#7DD3FC` a 12%, texto `#F5F5F7`.
- Selecionado: fundo `#7DD3FC` cheio e texto branco.

## Estados obrigatórios de todo componente

Normal, pressionado, foco de teclado, desabilitado e, quando houver
conteúdo assíncrono, carregando (skeleton), vazio e erro com ação de tentar
de novo. Som de interface opcional em `Sons/` (clique, pop, sucesso).
