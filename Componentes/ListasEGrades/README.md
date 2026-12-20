# Listas e grades

Coleções escaneáveis: célula consistente, separador discreto, estados de vazio e carregamento desenhados.

## Regras

- Célula com anatomia fixa: mídia, título, subtítulo, acessório.
- Estado vazio ensina o próximo passo; esqueleto ao carregar, não tela branca.
- Grade com proporção de imagem fixa e respiro uniforme.
- Busca e filtro visíveis quando a coleção passa de uma tela.

## Estados obrigatórios

Normal, pressionado/ativo, foco (teclado), desabilitado e, quando aplicável,
carregando, vazio e erro. Estado não desenhado e bug esperando acontecer.

## Aparência por biblioteca

Aplique cor, raio, elevacao/material e tipografia da biblioteca escolhida em
`../../Bibliotecas/`. Se a biblioteca tem guia próprio de componente
(AppleDesign, GoogleDesign), ele vence este guia geral.
