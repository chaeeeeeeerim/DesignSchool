# Referências — Liquid Glass Effect (Apple)

## Fonte oficial / principal

- [https://developer.apple.com/design/human-interface-guidelines/materials](https://developer.apple.com/design/human-interface-guidelines/materials)

## Skill de implementação neste banco

- [Skills/liquid-glass/SKILL.md](../../../Skills/liquid-glass/SKILL.md) —
  vidro com refração real na web: renderizador WebGL2 (painéis, lentes,
  vidro grosso com ray tracing, variante SVG para barra fixa) vendorizado
  de [tombanaszek1-sketch/liquid-glass-skill](https://github.com/tombanaszek1-sketch/liquid-glass-skill)
  sob licença MIT, com crédito em
  [Skills/liquid-glass/ORIGEM.md](../../../Skills/liquid-glass/ORIGEM.md).
  Esta biblioteca define o estilo e os tokens; a skill implementa.
  Aviso de desempenho: WebGL/ray tracing é pesado em aparelho fraco
  (celular de entrada, projetor) — poucos elementos flutuantes, fallback
  blur/transparência e respeito a `prefers-reduced-motion` e
  `prefers-reduced-transparency`.

## Fóruns, comunidades e sites atuais

- [Apple Developer Forums](https://developer.apple.com/forums/)
- [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/)
- [Apple Design Resources](https://developer.apple.com/design/resources/)
- [Figma Community](https://www.figma.com/community)
- [Mobbin — telas reais de apps](https://mobbin.com/)
- [Refero — produtos web reais](https://refero.design/)

## Como estudar sem copiar asset

1. Abra a fonte oficial e leia princípios antes de olhar telas.
2. Compare 5 telas do mesmo tipo (Mobbin/Refero) e anote medidas,
   hierarquia e estados — não baixe screenshot para o repositório.
3. Recrie com os tokens desta biblioteca e a prancha de referência
   original do DesignSchool; asset de marca fica no dono.
4. Registre no tutorial o que foi medido e o que é aproximação honesta.
