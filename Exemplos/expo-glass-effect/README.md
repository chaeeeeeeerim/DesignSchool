# expo-glass-effect - Liquid Glass nativo

O pacote `expo-glass-effect` expõe o material Liquid Glass do sistema no
**iOS 26+** (`GlassView` e `GlassContainer`). No Android, na web e em iOS
antigo, o `GlassView` vira uma `View` comum, sem efeito: o fallback e
responsabilidade do app, normalmente `expo-blur`.

## Instalação

```bash
npx expo install expo-glass-effect expo-blur
```

## Regras

- Checar `isLiquidGlassAvailable()` e `isGlassEffectAPIAvailable()` antes
  de confiar no vidro.
- Nada de `backgroundColor` solido sobre o `GlassView`; usar `tintColor`.
- Nao animar `opacity` do vidro; animar `glassEffectStyle`.
- Respeitar Reduzir Transparencia com superficie solida.
- Pecas que devem se fundir moram dentro do mesmo `GlassContainer`.

Codigo em `App.tsx` (trecho ilustrativo de app Expo; requer projeto Expo
com os pacotes instalados para rodar).
