# Plugin DesignSchool — um banco, vários agentes

O mesmo conteúdo servido no formato de cada agente. Instale num projeto
com `python3 Plugin/cli/designschool.py instalar <pasta>` ou copie o
adaptador do seu agente.

| Agente | Formato incluído | Onde fica |
|---|---|---|
| Claude Code | Plugin + skills + commands + agent + MCP | `.claude-plugin/`, `Skills/`, `commands/`, `agents/`, `.mcp.json` |
| Codex / agentes AGENTS.md | Instruções + skills | `AGENTS.md`, `.agents/skills/` |
| Cursor | Regra + MCP | `.cursor/rules/design-school.mdc` |
| Muse | Instruções do repositório | `.github/muse-instructions.md` |
| Windsurf | Regras | `.windsurfrules` |
| Cline | Regras | `.muserules` |
| Continue | Regra | `.continue/rules/design-school.md` |
| Gemini CLI | Contexto | `GEMINI.md` |
| Aider | Convenções | `CONVENTIONS.md` |
| OpenCode / outros MCP | Servidor MCP stdio | `Plugin/mcp/designschool_mcp.py` |
| Kaname Code | Manifesto de plugin + MCP/CLI | `kaname-code.plugin.json` |
| Humano no terminal | CLI | `Plugin/cli/designschool.py` |

## CLI

```bash
python3 Plugin/cli/designschool.py listar
python3 Plugin/cli/designschool.py buscar roblox
python3 Plugin/cli/designschool.py tutorial LiquidGlassEffect
python3 Plugin/cli/designschool.py tokens AppleDesign
python3 Plugin/cli/designschool.py materiais Sons
python3 Plugin/cli/designschool.py instalar ~/meu-projeto
```
