---
name: design-school
description: Aplicar um estilo de design do banco DesignSchool (Apple Design, Google/Material, Old Roblox, Actual Roblox, Liquid Glass, retro, cute, gaming e dezenas de outros) ao criar ou alterar uma interface. Use quando o pedido citar um estilo, uma plataforma (iOS, Android, Roblox, web) ou pedir uma aparência específica.
---

# Design School - aplicar um estilo

## Procedimento

1. **Localize a biblioteca.** Índice em `catalogo.json` na raiz do
   DesignSchool; estilos em `Bibliotecas/{Old,New,Profissional,General}/`.
   Pedido vago ("deixa bonito", "moderno") passa antes pela skill
   `escolher-estilo`.
2. **Leia a biblioteca inteira**: README (princípios, assinatura visual,
   quando usar/evitar) e `GUIA.md`/`tokens.json` quando existirem.
3. **Extraia as decisões** antes de codar: paleta e papéis de cor,
   tipografia, raios, espaçamento, elevacao/material, iconografia e
   movimento. Anote de onde cada decisão veio.
4. **Construa com componentes** de `Componentes/` (anatomia e estados) e
   tokens, não valores soltos repetidos.
5. **Não misture estilos** sem declarar. Se o pedido mistura (ex.: "Roblox
   clássico mas com vidro moderno"), declare a mistura e qual biblioteca
   manda em cada parte.
6. **Revise** com a skill `revisar-ui` e o checklist de
   `Acessibilidade/README.md`.
7. **Entregue declarando**: biblioteca usada, princípios aplicados e
   qualquer desvio consciente (com o motivo).

## Limites honestos

- Liquid Glass nativo (`expo-glass-effect`) só existe no iOS 26+; Android e
  web recebem simulação com blur. Diga isso em vez de prometer o material.
- Fonte e ícone proprietários (SF, Google Sans, Builder Sans, SF Symbols)
  não se redistribuem: use a alternativa aberta indicada em `Fontes/` e
  `Icones/`, ou a fonte do sistema na plataforma certa.
- Estilo retro (Old) e datado de proposito; não "modernize" sem o pedido.
