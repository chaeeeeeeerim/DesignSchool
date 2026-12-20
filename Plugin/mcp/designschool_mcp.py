#!/usr/bin/env python3
"""DesignSchool MCP server (stdio, JSON-RPC 2.0, so biblioteca padrao).

Serve o banco de design para qualquer agente com MCP: Claude Code,
Cursor, VS Code, Windsurf, Cline, Continue, Codex, Gemini CLI, OpenCode
e Kaname Code. Ferramentas: listar_bibliotecas, buscar_design,
obter_biblioteca, obter_tutorial, obter_componentes, obter_tokens,
listar_materiais.
"""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
CATALOGO = json.loads((RAIZ / "catalogo.json").read_text(encoding="utf-8"))
BIBLIOTECAS = CATALOGO["bibliotecas"]


def achar(termo):
    termo = (termo or "").strip().lower()
    for bib in BIBLIOTECAS:
        chave = Path(bib["pasta"]).name.lower()
        if termo in (chave, bib["nome"].lower()):
            return bib
    for bib in BIBLIOTECAS:
        if termo in bib["nome"].lower() or termo in " ".join(
                bib.get("tags", [])).lower():
            return bib
    return None


def ler(rel):
    caminho = RAIZ / rel
    if caminho.is_file():
        return caminho.read_text(encoding="utf-8")
    return f"Arquivo nao encontrado: {rel}"


def listar_bibliotecas(categoria=None):
    itens = [b for b in BIBLIOTECAS
             if not categoria or b["categoria"].lower() == categoria.lower()]
    return "\n".join(
        f"- {Path(b['pasta']).name} ({b['categoria']}) — {b['nome']} "
        f"[{b['pasta']}]" for b in itens)


def buscar_design(termo):
    termo = (termo or "").lower()
    achados = []
    for bib in BIBLIOTECAS:
        texto = " ".join([bib["nome"], bib["categoria"],
                          " ".join(bib.get("tags", []))]).lower()
        if all(p in texto for p in termo.split()):
            achados.append(bib)
    if not achados:
        return "Nada encontrado. Tente: apple, google, roblox, vidro, cute, dashboard."
    return "\n".join(
        f"- {Path(b['pasta']).name} ({b['categoria']}) — {b['nome']}"
        for b in achados)


def obter_biblioteca(nome):
    bib = achar(nome)
    if not bib:
        return f"Biblioteca nao encontrada: {nome}\n" + listar_bibliotecas()
    partes = [ler(f"{bib['pasta']}/README.md")]
    guia = RAIZ / bib["pasta"] / "GUIA.md"
    if guia.is_file():
        partes.append(guia.read_text(encoding="utf-8"))
    return "\n\n---\n\n".join(partes)


def obter_arquivo_da_biblioteca(nome, arquivo):
    bib = achar(nome)
    if not bib:
        return f"Biblioteca nao encontrada: {nome}"
    return ler(f"{bib['pasta']}/{arquivo}")


def listar_materiais(tipo=None):
    manifesto = json.loads(
        (RAIZ / "materiais-manifest.json").read_text(encoding="utf-8"))
    itens = manifesto["arquivos"]
    if tipo:
        itens = [i for i in itens if i["caminho"].lower().startswith(
            tipo.lower())]
    return "\n".join(f"- {i['caminho']} ({i['bytes']} bytes)"
                      for i in itens)


FERRAMENTAS = [
    {"name": "listar_bibliotecas",
     "description": "Lista as bibliotecas de estilo do DesignSchool, opcionalmente por categoria (Old, New, Profissional, General).",
     "inputSchema": {"type": "object", "properties": {
         "categoria": {"type": "string"}}}},
    {"name": "buscar_design",
     "description": "Busca bibliotecas por termo, tag ou plataforma (ex.: roblox, vidro, cute, dashboard).",
     "inputSchema": {"type": "object", "properties": {
         "termo": {"type": "string"}}, "required": ["termo"]}},
    {"name": "obter_biblioteca",
     "description": "README e guia completo de uma biblioteca de estilo.",
     "inputSchema": {"type": "object", "properties": {
         "nome": {"type": "string"}}, "required": ["nome"]}},
    {"name": "obter_tutorial",
     "description": "Tutorial passo a passo para recriar o design da biblioteca.",
     "inputSchema": {"type": "object", "properties": {
         "nome": {"type": "string"}}, "required": ["nome"]}},
    {"name": "obter_componentes",
     "description": "Receitas de componentes (botao, card, navegacao, campo) da biblioteca.",
     "inputSchema": {"type": "object", "properties": {
         "nome": {"type": "string"}}, "required": ["nome"]}},
    {"name": "obter_tokens",
     "description": "Tokens de design (cores, fonte, raio, espacamento) em JSON.",
     "inputSchema": {"type": "object", "properties": {
         "nome": {"type": "string"}}, "required": ["nome"]}},
    {"name": "listar_materiais",
     "description": "Lista materiais reais: fontes TTF, imagens, texturas e sons. Filtro opcional por pasta (Fontes, Imagens, Materiais, Sons).",
     "inputSchema": {"type": "object", "properties": {
         "tipo": {"type": "string"}}}},
]


def chamar(nome, argumentos):
    argumentos = argumentos or {}
    if nome == "listar_bibliotecas":
        return listar_bibliotecas(argumentos.get("categoria"))
    if nome == "buscar_design":
        return buscar_design(argumentos.get("termo", ""))
    if nome == "obter_biblioteca":
        return obter_biblioteca(argumentos.get("nome", ""))
    if nome == "obter_tutorial":
        return obter_arquivo_da_biblioteca(
            argumentos.get("nome", ""), "tutorial.md")
    if nome == "obter_componentes":
        return obter_arquivo_da_biblioteca(
            argumentos.get("nome", ""), "componentes.md")
    if nome == "obter_tokens":
        return obter_arquivo_da_biblioteca(
            argumentos.get("nome", ""), "tokens.json")
    if nome == "listar_materiais":
        return listar_materiais(argumentos.get("tipo"))
    return f"Ferramenta desconhecida: {nome}"


def responder(id_, resultado):
    sys.stdout.write(json.dumps(
        {"jsonrpc": "2.0", "id": id_, "result": resultado}) + "\n")
    sys.stdout.flush()


def main():
    for linha in sys.stdin:
        linha = linha.strip()
        if not linha:
            continue
        try:
            pedido = json.loads(linha)
        except json.JSONDecodeError:
            continue
        metodo = pedido.get("method", "")
        id_ = pedido.get("id")
        if metodo == "initialize":
            responder(id_, {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "designschool", "version": "0.2.0"},
            })
        elif metodo == "tools/list":
            responder(id_, {"tools": FERRAMENTAS})
        elif metodo == "tools/call":
            params = pedido.get("params", {})
            texto = chamar(params.get("name", ""),
                           params.get("arguments", {}))
            responder(id_, {"content": [{"type": "text", "text": texto}]})
        elif metodo == "ping":
            responder(id_, {})
        elif id_ is not None:
            responder(id_, {})


if __name__ == "__main__":
    main()
