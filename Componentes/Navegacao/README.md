# Navegação

Tab bar, navigation bar/rail, menu lateral, breadcrumbs e voltar: onde estou e para onde posso ir.

## Regras

- Destino atual sempre evidente (cor, indicador ou peso).
- 3 a 5 destinos principais no mobile; o resto vai para menu ou perfil.
- Voltar previsível e gesto padrão da plataforma preservado.
- Rótulo junto do ícone nos destinos principais.

## Estados obrigatórios

Normal, pressionado/ativo, foco (teclado), desabilitado e, quando aplicável,
carregando, vazio e erro. Estado não desenhado e bug esperando acontecer.

## Aparência por biblioteca

Aplique cor, raio, elevacao/material e tipografia da biblioteca escolhida em
`../../Bibliotecas/`. Se a biblioteca tem guia próprio de componente
(AppleDesign, GoogleDesign), ele vence este guia geral.
