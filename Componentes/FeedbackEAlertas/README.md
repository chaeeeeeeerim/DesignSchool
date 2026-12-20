# Feedback e alertas

Toast, banner, badge e alerta: o sistema respondendo o que aconteceu e o que fazer agora.

## Regras

- Sucesso discreto e passageiro; erro persistente até ser resolvido.
- Mensagem diz o que houve e o próximo passo, sem código de erro cru.
- Badge só para número que pede ação; badge permanente vira paisagem.
- Nunca só cor: ícone e texto acompanham o estado.

## Estados obrigatórios

Normal, pressionado/ativo, foco (teclado), desabilitado e, quando aplicável,
carregando, vazio e erro. Estado não desenhado e bug esperando acontecer.

## Aparência por biblioteca

Aplique cor, raio, elevacao/material e tipografia da biblioteca escolhida em
`../../Bibliotecas/`. Se a biblioteca tem guia próprio de componente
(AppleDesign, GoogleDesign), ele vence este guia geral.
