# Botões

Ação primária, secundária, terciária e destrutiva; tamanho, raio e peso seguem a biblioteca escolhida.

## Regras

- Rótulo com verbo (Salvar, Excluir, Jogar), nunca OK genérico em ação destrutiva.
- Um primário por tela ou folha; o resto recua em peso visual.
- Estados: normal, pressionado, foco, desabilitado, carregando (com rótulo mantido).
- Alvo mínimo 44pt/48dp mesmo se o desenho for menor.

## Estados obrigatórios

Normal, pressionado/ativo, foco (teclado), desabilitado e, quando aplicável,
carregando, vazio e erro. Estado não desenhado e bug esperando acontecer.

## Aparência por biblioteca

Aplique cor, raio, elevacao/material e tipografia da biblioteca escolhida em
`../../Bibliotecas/`. Se a biblioteca tem guia próprio de componente
(AppleDesign, GoogleDesign), ele vence este guia geral.
