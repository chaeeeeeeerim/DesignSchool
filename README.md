# DesignSchool

**DesignSchool Plugin/Skill for IA Agents** - um banco de designs com
materiais, guias e referências para agentes de código e codadores humanos
aprenderem, escolherem e aplicarem estilos de design com fidelidade:
Apple Design, Google Design, Old Roblox, Actual Roblox, Liquid Glass e
dezenas de outros.

## Como usar

### Se você é um agente de código

1. Leia `AGENTS.md` (regras da casa) e `Skills/design-school/SKILL.md`.
2. Escolha a biblioteca em `Bibliotecas/` ou consulte `catalogo.json`.
3. Leia o README (e o `GUIA.md`, quando existir) da biblioteca escolhida.
4. Aplique princípios e assinatura visual; não misture estilos sem avisar.
5. Confira o resultado com `Skills/revisar-ui/SKILL.md`.

### Se você é humano

Comece por `Guias/como-escolher-um-estilo.md`, navegue pelas
`Bibliotecas/` e use `Guias/como-pedir-para-um-agente.md` para pedir a
aplicação a um agente de código.

## Estrutura

| Pasta | O que tem |
|---|---|
| `Bibliotecas/` | Os estilos: `Old/`, `New/`, `Profissional/` e `General/` |
| `Componentes/` | Anatomia e estados de botões, cards, navegação, formulários... |
| `Skills/` | Skills prontas para agentes (design-school, escolher-estilo, revisar-ui, liquid-glass) |
| `Fontes/` | Catálogo de fontes por estilo, com licença de cada uma |
| `Icones/` | Conjuntos de ícones abertos e proprietários, e quando usar cada um |
| `Tokens/` | Tokens de design: cor, espaçamento, raio, tipografia |
| `Animacoes/` | Movimento: durações, easing, molas e regras por estilo |
| `Acessibilidade/` | Checklist de contraste, alvo de toque, foco e movimento |
| `Guias/` | Guias transversais: escolher estilo, pedir para agente, cor, tipo... |
| `Referencias/` | Fontes oficiais, glossário e regras de licença e marca |
| `Exemplos/` | Exemplos executáveis: Liquid Glass web, expo-glass-effect, Roblox UI |
| `Modelos/` | Templates para biblioteca, componente, brief e revisão |
| `Ferramentas/` | Scripts de validação do catálogo |
| `catalogo.json` | Índice de todas as bibliotecas, legível por máquina |

## Bibliotecas em destaque

- [Apple Design](Bibliotecas/Profissional/AppleDesign/README.md)
- [Google Design (Material)](Bibliotecas/Profissional/GoogleDesign/README.md)
- [Old Roblox Design](Bibliotecas/Old/OldRoblox/README.md)
- [Actual Roblox Design](Bibliotecas/New/ActualRoblox/README.md)
- [Liquid Glass Effect](Bibliotecas/New/LiquidGlassEffect/README.md)

## Regras de ouro

- Estilo escolhido e estilo aplicado: nada de misturar sem declarar.
- Material proprietário (fonte, ícone, asset de marca) não se redistribui
  aqui; o banco ensina e aponta para a fonte oficial.
- Toda biblioteca nova entra com README completo e registro no catálogo.

## Novidades da v0.2 — banco cheio

- **Cada uma das 39 bibliotecas** ganhou `tokens.json`, `componentes.md`,
  `referencias.md` (fóruns e sites atuais) e `tutorial.md` passo a passo.
- **Fontes reais** em `Fontes/arquivos/`: 16 arquivos `.ttf` abertos
  (Inter, Roboto, Montserrat, Nunito, IBM Plex Sans, Arimo e mais), com
  licença OFL ao lado, `fontes.css` e espécime visual.
- **Imagens de referência** em `Imagens/referencia/`: 16 pranchas
  originais com tela, componentes e paleta de cada estilo principal.
- **Materiais** em `Materiais/texturas/`: 18 texturas PNG (studs, papel
  pautado, mesh, cromo, bolhas, mármore, carbono e mais).
- **Sons** em `Sons/`: 16 efeitos WAV sintetizados (clique, pop, sucesso,
  erro, moeda, nível, glitch e mais).
- **Ícones** em `Icones/svg/`: 30 ícones desenhados, `currentColor`.
- **Componentes em código** em `Componentes/codigo/`: HTML/CSS/JS, React,
  React Native/Expo, SwiftUI, Kotlin Compose e Roblox Luau.
- **Tutoriais aprofundados** em `Tutoriais/` para Apple, Google, Old
  Roblox, Actual Roblox, Liquid Glass e mais, com medidas e erros comuns.
- **Fóruns e sites atuais** em `Referencias/foruns-e-sites.md`.
- **Plugin para vários agentes** em `Plugin/`: servidor MCP em Python
  puro, CLI, instaladores e adaptadores para Claude Code, Codex, Cursor,
  Copilot, Windsurf, Cline, Continue, Gemini CLI, Aider, OpenCode e
  Kaname Code (`@designschool`).

- **Skill Liquid Glass com refração real** em
  [Skills/liquid-glass/](Skills/liquid-glass/SKILL.md): renderizador
  WebGL2 que entorta o fundo nas bordas (não é só blur), vendorizado de
  tombanaszek1-sketch/liquid-glass-skill sob MIT, com guia em português,
  regras de desempenho para aparelho fraco e crédito preservado.

```bash
python3 Plugin/cli/designschool.py buscar roblox
python3 Plugin/cli/designschool.py tutorial LiquidGlassEffect
python3 Plugin/cli/designschool.py instalar ~/meu-projeto
```
