# Cards

Superfície que agrupa um assunto: imagem, título, metadado e ação, tocável inteira quando navega.

## Regras

- Um assunto por card; hierarquia interna título > metadado > ação.
- Imagem com proporção fixa para a grade não pular ao carregar.
- Elevação, borda ou preenchimento: um sinal de separação, não os três.
- Card inteiro tocável pede feedback de pressionado na superfície toda.

## Estados obrigatórios

Normal, pressionado/ativo, foco (teclado), desabilitado e, quando aplicável,
carregando, vazio e erro. Estado não desenhado e bug esperando acontecer.

## Aparência por biblioteca

Aplique cor, raio, elevacao/material e tipografia da biblioteca escolhida em
`../../Bibliotecas/`. Se a biblioteca tem guia próprio de componente
(AppleDesign, GoogleDesign), ele vence este guia geral.
