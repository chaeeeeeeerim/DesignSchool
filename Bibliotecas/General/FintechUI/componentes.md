# Componentes — Fintech UI (bancos e financas)

Receitas com os valores desta biblioteca. Tokens completos em
[`tokens.json`](tokens.json); código pronto em
[`Componentes/codigo/`](../../../Componentes/codigo/).

## Botão primário

- Altura 48px (mínimo 44px), padding lateral 24px, raio 18px.
- Fundo `#22C55E`, texto `#FFFFFF`, fonte Inter 16px peso 700.
- Estado pressionado: escurecer 8% e escala 0.98 em 120ms.
- Foco de teclado: anel de 2px em `#38BDF8` com 2px de respiro.
- Desabilitado: opacidade 0.45, sem sombra, cursor padrão.

```css
.botao-fintechui {
  height: 48px; padding: 0 24px; border: 0; border-radius: 18px;
  background: #22C55E; color: #FFFFFF;
  font: 700 16px "Inter", system-ui, sans-serif;
  transition: transform 120ms ease, filter 120ms ease;
}
.botao-fintechui:active { transform: scale(0.98); filter: brightness(0.92); }
.botao-fintechui:focus-visible { outline: 2px solid #38BDF8; outline-offset: 2px; }
```

## Card

- Superfície `#121A2E` sobre fundo `#0A0F1E`, raio 18px, padding 20px.
- Título 20px peso 700 em `#F1F5F9`; apoio 14px com 70% de opacidade.
- Sombra suave e larga (nunca preta dura, salvo estilo que pede sombra dura).
- Card inteiro clicável quando leva a um destino; alvo mínimo 44px.

## Navegação

- Barra inferior flutuante no celular ou lateral fixa no desktop.
- Item ativo em `#22C55E` com rótulo visível; inativos em `#F1F5F9` a 60%.
- Ícone desenhado de `Icones/svg/` (24px, traço 1.8) + rótulo 12px.
- Nunca só ícone sem rótulo em navegação principal.

## Campo de busca / formulário

- Altura 48px, raio 18px, fundo `#121A2E`, borda 1px a 15% de `#F1F5F9`.
- Rótulo acima do campo, ajuda abaixo, erro em texto + cor (nunca só cor).
- Foco: borda `#22C55E` de 2px. Placeholder nunca substitui o rótulo.

## Chip / filtro

- Altura 36px, raio 999px, fundo `#22C55E` a 12%, texto `#F1F5F9`.
- Selecionado: fundo `#22C55E` cheio e texto branco.

## Estados obrigatórios de todo componente

Normal, pressionado, foco de teclado, desabilitado e, quando houver
conteúdo assíncrono, carregando (skeleton), vazio e erro com ação de tentar
de novo. Som de interface opcional em `Sons/` (clique, pop, sucesso).
