# Web UI (padrões de site e web app)

- **Categoria:** General
- **Era:** atual
- **Plataformas:** web
- **Tags:** web,site,responsivo
- **Status neste banco:** referência

Padrões de web: grade responsiva, navegação no topo ou lateral, estados de hover e foco, e conteúdo que se adapta da tela grande ao celular.

## Princípios

- Responsivo por conteúdo, não por aparelho: quebra onde aperta.
- Hover, foco e teclado fazem parte do design, não são extras.
- URL e histórico são parte da interface: voltar precisa funcionar.

## Assinatura visual

- Container com largura máxima e margens fluidas.
- Tipografia fluida com clamp, grade de 12 colunas ou CSS grid livre.
- Componentes com estados hover/focus/active/disabled especificados.

## Quando usar

sites, web apps, painéis e lojas online.

## Quando evitar

ignorar teclado e leitor de tela achando que e só visual.

## Como pedir para um agente

> Use a biblioteca `General/WebUI` do DesignSchool. Leia este README e
> `Guias/como-pedir-para-um-agente.md`, aplique os princípios e a assinatura
> visual acima, e não misture com outro estilo sem me avisar. No fim, liste
> o que foi aplicado de cada princípio.

## Fonte oficial / referência

- [MDN: design responsivo](https://developer.mozilla.org/pt-BR/docs/Learn_web_development/Core/CSS_layout/Responsive_Design)

> Marcas, nomes e materiais de terceiros pertencem aos seus donos. Este guia
> ensina princípios e referência fontes oficiais; não redistribui assets,
> fontes ou ícones proprietários. Ver `Referencias/licencas-e-marcas.md`.
