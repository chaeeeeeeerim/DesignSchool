---
name: liquid-glass
description: Vidro Liquid Glass de verdade para web, com refração real (não só blur) — renderizador WebGL2 que entorta o fundo nas bordas, separa as cores (dispersão), amplia como lente e reage ao toque. Use quando o pedido for "Liquid Glass", "igual ao iOS 26", "vidro de verdade", refração, botão/tab bar/card/toggle/slider de vidro, comparação blur x vidro real, ou objeto de vidro 3D numa página, em qualquer idioma. Se for só painel fosco sem refração, use a biblioteca Glassmorphism do banco.
---

# Liquid Glass — refração real na web

Vidro de verdade entorta a luz; `backdrop-filter: blur()` só mistura os
pixels atrás. Esta skill traz um renderizador testado que faz a dobra:
`assets/liquid-glass.js` (WebGL2, sem dependências) e
`assets/liquid-glass.css` (camadas e componentes). Copie os dois para o
projeto; não reescreva os shaders de memória — eles carregam correções de
artefatos fáceis de reintroduzir.

- Markup pronto de cada componente: [references/components.md](references/components.md)
- Guia original completo (presets, API de atributos, armadilhas):
  [references/guia-original-en.md](references/guia-original-en.md)
- Origem, licença e crédito: [ORIGEM.md](ORIGEM.md) e [LICENSE](LICENSE)
- Estilo e tokens no banco: biblioteca `Bibliotecas/New/LiquidGlassEffect/`
  (leia README, `tokens.json`, `componentes.md` e `tutorial.md` antes de
  desenhar; esta skill é a implementação, a biblioteca é o estilo).

## Escolha a técnica

| Situação | Use | Por quê |
|---|---|---|
| Hero, seção ou card com fundo próprio (padrão, foto, vídeo) | **Palco WebGL** `data-glass-stage` | Controle total: refração, dispersão, lentes, comparação arrastável; funciona em todo navegador com WebGL2 |
| Objeto que deve parecer físico: pílula, botão, selo que amplia, inclina e ondula no toque | **Vidro grosso** `data-glass="thick"` dentro de um palco | Laje com ray tracing por pixel: centro ampliado, borda espelhada, franjas de arco-íris, inclinação 3D |
| Elemento flutuando sobre tudo (nav fixa, dock sobre HTML normal) | **Vidro SVG** `data-svg-glass` | Fica acima dos canvas; o filtro de deslocamento refrata o HTML real embaixo, texto incluído. Só Chromium; nos outros cai para blur |
| Objeto de vitrine, "vidro 3D", esfera ou pílula de vidro | **Sólido** `data-glass-solid` | Ray tracing com reflexão interna total, a imagem vira como numa esfera |
| Só painel fosco, sem refração | não é esta skill | Use a biblioteca Glassmorphism |

Vidro precisa de algo para entortar. Sobre cor chapada a refração some e
o resultado parece blur barato: dê ao palco um fundo com detalhe (os
fundos embutidos `silk`, `gold`, `type`, `bokeh`, `ember`, `blue`,
`pool`, `city`, `map`, `sunset`, `code`, `grid`, ou foto/vídeo) e avise
o usuário.

## Começo rápido

1. Copie `assets/liquid-glass.js` e `assets/liquid-glass.css` para o
   projeto (site estático: ao lado do `index.html`; Next.js: `public/`).
2. Markup:

```html
<link rel="stylesheet" href="liquid-glass.css">

<section data-glass-stage data-backdrop="silk">
  <h1>Manchete</h1>
  <article data-glass="panel" data-refract="44" data-bezel="40" style="border-radius:28px">…</article>
  <button data-glass="panel" data-refract="22" data-bezel="20" style="border-radius:999px">Limpar</button>
</section>

<script type="module">
  import { initLiquidGlass } from './liquid-glass.js';
  const { stages } = await initLiquidGlass();
</script>
```

O `import` de módulo não roda em `file://` (clique duplo). Sirva a pasta
(`python3 -m http.server`) e avise o usuário na entrega.

3. React/Next.js: renderize o markup normalmente e chame
   `initLiquidGlass()` num `useEffect` de componente cliente. O
   renderizador relê posição, tamanho, raio e atributos a cada quadro,
   então mudança de estado não pede chamada nova; chamar de novo é
   seguro (StrictMode, troca de rota).

A forma do vidro é a caixa e o `border-radius` do próprio elemento; o
vidro é pintado pelo canvas atrás do conteúdo, então elemento
`[data-glass]` precisa de fundo transparente (o CSS já faz isso).

## Regras da casa (DesignSchool)

- **Clear Liquid Glass é transparente**: fundo atrás borrado, refração
  puxando levemente as bordas, brilho especular. Nunca só uma borda
  branca com aerógrafo branco por cima.
- **Vidro só em controle flutuante** (nav, tab bar, botão, toggle,
  slider, folha). Sidebar, card de conteúdo e tabela em vidro viram
  ruído e custam desempenho.
- **Alvo mínimo de 44px** e **contraste 4.5:1** do texto sobre o vidro,
  medidos sobre o fundo real mais claro e mais escuro que passa atrás.
- **Ícone desenhado** (SVG), nunca emoji de teclado na interface.
- Estados completos: foco visível, pressionado, desabilitado — vidro não
  pode esconder o estado.
- Revise com a skill `revisar-ui` e `Acessibilidade/README.md`.

## Desempenho — aviso honesto

Vidro WebGL e principalmente o vidro grosso com ray tracing por pixel são
**pesados**. Em aparelho fraco — Galaxy A06, projetor HY320 e afins — o
excesso trava e esquenta:

- Poucos elementos de vidro por tela, e só os flutuantes. Um palco por
  seção do tamanho da tela; navegadores permitem cerca de 16 contextos
  WebGL por página.
- Limites por palco: até 24 painéis, 12 lentes, 16 fills, 8 tiles e 6
  vidros grossos. Trate como teto, não como meta: em aparelho fraco,
  fique bem abaixo.
- **Fallback sempre**: sem WebGL2, contexto de GPU perdido ou foto de
  outra origem sem CORS, a página cai para blur CSS em vez de quebrar —
  confira se o fallback está legível, não só presente.
- Respeite `prefers-reduced-motion` (sem ondulação/inclinação) e
  `prefers-reduced-transparency` (vidro vira superfície sólida legível).
- Teste no aparelho de verdade antes de chamar de pronto; passar aqui
  não é prova no celular nem no projetor.

## Limites que precisam ser ditos

- O vidro WebGL refrata o fundo do palco, outros vidros e formas
  `data-fill`, mas não o texto HTML por cima (o texto fica nítido, que é
  o desejado). Para vidro sobre HTML qualquer, use a variante SVG.
- Vidro SVG só refrata em navegadores Chromium; Safari e Firefox recebem
  blur CSS.
- Foto de outro domínio precisa de cabeçalho CORS, senão o WebGL recusa
  os pixels.
- Isto é simulação web do material da Apple, não o Liquid Glass nativo
  do iOS 26 (`expo-glass-effect` só existe lá; Android recebe simulação).
  "Liquid Glass" é nome da Apple; este material não é afiliado a ela.

## Instalar a skill original direto da fonte

No Claude Code, a skill original também instala como plugin:

```text
/plugin marketplace add tombanaszek1-sketch/liquid-glass-skill
/plugin install liquid-glass@liquid-glass
```

Aqui no DesignSchool ela já vem vendorizada nesta pasta (MIT, com
licença e crédito preservados — ver [ORIGEM.md](ORIGEM.md)), então
agente que lê este banco não precisa instalar nada a mais.
