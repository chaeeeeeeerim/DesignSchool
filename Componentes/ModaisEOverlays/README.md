# Modais e overlays

Folhas, dialogs, menus e popovers: camada temporária sobre a tela, com saída obvia.

## Regras

- Dialog só para decisão curta; tarefa longa vira tela ou folha grande.
- Saída obvia: botão de fechar, arrastar para baixo ou tocar fora quando seguro.
- Foco preso dentro do modal e devolvido ao fechar.
- Ação destrutiva nomeada e separada da ação segura.

## Estados obrigatórios

Normal, pressionado/ativo, foco (teclado), desabilitado e, quando aplicável,
carregando, vazio e erro. Estado não desenhado e bug esperando acontecer.

## Aparência por biblioteca

Aplique cor, raio, elevacao/material e tipografia da biblioteca escolhida em
`../../Bibliotecas/`. Se a biblioteca tem guia próprio de componente
(AppleDesign, GoogleDesign), ele vence este guia geral.
