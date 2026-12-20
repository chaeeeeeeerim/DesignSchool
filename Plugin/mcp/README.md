# DesignSchool MCP

Servidor MCP em Python puro (sem dependências) que serve o banco para
qualquer agente com suporte a MCP. Ferramentas: `listar_bibliotecas`,
`buscar_design`, `obter_biblioteca`, `obter_tutorial`,
`obter_componentes`, `obter_tokens`, `listar_materiais`.

## Configuração (ajuste o caminho do clone)

Claude Code (`.mcp.json` na raiz do projeto, já incluído neste repo):

```json
{ "mcpServers": { "designschool": {
  "command": "python3",
  "args": ["/caminho/DesignSchool/Plugin/mcp/designschool_mcp.py"] } } }
```

Cursor (`~/.cursor/mcp.json` ou `.cursor/mcp.json`): mesmo formato.
VS Code (`.vscode/mcp.json`): mesmo formato com a chave `servers`.
Windsurf, Cline, Continue, Codex, Gemini CLI, OpenCode e Kaname Code:
adicione um servidor MCP stdio com o comando
`python3 /caminho/DesignSchool/Plugin/mcp/designschool_mcp.py`.

## Teste rápido

```bash
printf '%s\n%s\n' \
 '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}' \
 '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' \
 | python3 Plugin/mcp/designschool_mcp.py
```
