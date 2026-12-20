# Barras e tab bars

Barra superior, barra de ferramentas e tab bar inferior: a moldura fixa da interface, onde o vidro costuma morar.

## Regras

- Moldura fixa não compete com conteúdo: neutra ou translúcida.
- Ação da tela na barra, não escondida em menu sem necessidade.
- Respeitar área segura (notch, indicador de início) com respiro próprio.
- Título da tela presente ou contexto obvio pela navegação.

## Estados obrigatórios

Normal, pressionado/ativo, foco (teclado), desabilitado e, quando aplicável,
carregando, vazio e erro. Estado não desenhado e bug esperando acontecer.

## Aparência por biblioteca

Aplique cor, raio, elevacao/material e tipografia da biblioteca escolhida em
`../../Bibliotecas/`. Se a biblioteca tem guia próprio de componente
(AppleDesign, GoogleDesign), ele vence este guia geral.
