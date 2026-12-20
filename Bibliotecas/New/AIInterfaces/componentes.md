# Componentes — AI Interfaces (interfaces de IA)

Receitas com os valores desta biblioteca. Tokens completos em
[`tokens.json`](tokens.json); código pronto em
[`Componentes/codigo/`](../../../Componentes/codigo/).

## Botão primário

- Altura 48px (mínimo 44px), padding lateral 24px, raio 24px.
- Fundo `#8B7CFF`, texto `#FFFFFF`, fonte Inter 16px peso 700.
- Estado pressionado: escurecer 8% e escala 0.98 em 120ms.
- Foco de teclado: anel de 2px em `#34D399` com 2px de respiro.
- Desabilitado: opacidade 0.45, sem sombra, cursor padrão.

```css
.botao-aiinterfaces {
  height: 48px; padding: 0 24px; border: 0; border-radius: 24px;
  background: #8B7CFF; color: #FFFFFF;
  font: 700 16px "Inter", system-ui, sans-serif;
  transition: transform 120ms ease, filter 120ms ease;
}
.botao-aiinterfaces:active { transform: scale(0.98); filter: brightness(0.92); }
.botao-aiinterfaces:focus-visible { outline: 2px solid #34D399; outline-offset: 2px; }
```

## Card

- Superfície `#17171F` sobre fundo `#0B0B10`, raio 24px, padding 20px.
- Título 20px peso 700 em `#F5F5F7`; apoio 14px com 70% de opacidade.
- Sombra suave e larga (nunca preta dura, salvo estilo que pede sombra dura).
- Card inteiro clicável quando leva a um destino; alvo mínimo 44px.

## Navegação

- Barra inferior flutuante no celular ou lateral fixa no desktop.
- Item ativo em `#8B7CFF` com rótulo visível; inativos em `#F5F5F7` a 60%.
- Ícone desenhado de `Icones/svg/` (24px, traço 1.8) + rótulo 12px.
- Nunca só ícone sem rótulo em navegação principal.

## Campo de busca / formulário

- Altura 48px, raio 24px, fundo `#17171F`, borda 1px a 15% de `#F5F5F7`.
- Rótulo acima do campo, ajuda abaixo, erro em texto + cor (nunca só cor).
- Foco: borda `#8B7CFF` de 2px. Placeholder nunca substitui o rótulo.

## Chip / filtro

- Altura 36px, raio 999px, fundo `#8B7CFF` a 12%, texto `#F5F5F7`.
- Selecionado: fundo `#8B7CFF` cheio e texto branco.

## Estados obrigatórios de todo componente

Normal, pressionado, foco de teclado, desabilitado e, quando houver
conteúdo assíncrono, carregando (skeleton), vazio e erro com ação de tentar
de novo. Som de interface opcional em `Sons/` (clique, pop, sucesso).
