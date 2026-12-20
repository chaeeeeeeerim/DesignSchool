# Animações e movimento

Movimento bom explica: de onde veio, para onde foi, o que mudou. Movimento
que só enfeita cansa e atrasa.

## Durações de partida

- Micro-feedback (pressionar, alternar): 100-150ms.
- Entrada/saida de elemento: 200-300ms.
- Transição de tela ou container: 300-450ms.
- Acima de 500ms só com motivo narrativo (comemoração, onboarding).

## Curvas

- Entrada: desacelera no fim (ease-out).
- Saída: acelera no começo (ease-in) e sai mais rápido do que entrou.
- Mola (spring): interfaces vivas - Liquid Glass, CuteKawaii, GamingUI;
  amortecimento alto para não balancar a tela inteira.
- Produto sério: curva padrão do sistema, sem bounce.

## Regras

- Animar `transform` e `opacity`; evitar animar largura/altura/top/left.
- Vidro não anima opacity: anima o estilo do efeito.
- Respeitar reduzir movimento: troca instantanea ou fade curto.
- Nada de animação infinita competindo com leitura.
