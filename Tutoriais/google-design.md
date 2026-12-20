# Tutorial — Google Design · Material 3

![Prancha de referência](../Imagens/referencia/google-design.png)

Biblioteca: [`Bibliotecas/Profissional/GoogleDesign/`](../Bibliotecas/Profissional/GoogleDesign/) ·
Tokens: [`tokens.json`](../Bibliotecas/Profissional/GoogleDesign/tokens.json) ·
Componentes: [`componentes.md`](../Bibliotecas/Profissional/GoogleDesign/componentes.md) ·
Referências e fóruns: [`referencias.md`](../Bibliotecas/Profissional/GoogleDesign/referencias.md)

## Medidas que fazem parecer Material

1. Grade de 8dp; margem 16dp no celular, 24dp em tela larga.
2. Navigation bar 80dp, indicador em pílula atrás do ícone ativo,
   rótulo 12sp sempre visível.
3. FAB 56dp raio 16dp, cor `primaryContainer`, ícone 24dp.
4. Card raio 12–16dp, elevação por tom de superfície (não sombra pesada).
5. Botão preenchido altura 40dp, raio 999dp, rótulo 14sp peso 500.
6. Campo de texto outlined raio 4dp, rótulo flutuante, apoio abaixo.

## Ordem de construção

1. Gere o esquema de cores a partir de uma cor-semente (papéis
   primary/onPrimary/container) em vez de pintar hex solto.
2. Tipografia Roboto na escala display/headline/title/body/label.
3. Componentes do catálogo Material antes de inventar componente novo.
4. Movimento padrão: 300ms, easing enfatizado, contenção de entrada.
5. Teste tema escuro: superfícies sobem de tom, não só invertem.

## Erros que denunciam a cópia

- Sombra de iOS em card Material.
- FAB redondo perfeito (Material 3 usa quadrado arredondado).
- Cor primária em tudo; container e superfície fazem o trabalho.

## Conferência final

- [ ] Medidas conferidas contra a prancha e a fonte oficial.
- [ ] Estados completos (pressionado, foco, desabilitado, vazio, erro).
- [ ] Contraste ≥ 4.5:1 e alvo de toque ≥ 44px.
- [ ] Nenhum asset proprietário redistribuído; fonte aberta dos arquivos.
