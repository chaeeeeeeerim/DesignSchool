#!/usr/bin/env python3
"""Valida catalogo, bibliotecas, links, plugin e materiais do DesignSchool."""
import hashlib
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
erros = []

catalogo = json.loads((RAIZ / "catalogo.json").read_text(encoding="utf-8"))
pastas_catalogo = set()
for item in catalogo["bibliotecas"]:
    pasta = RAIZ / item["pasta"]
    pastas_catalogo.add(item["pasta"])
    for arquivo in ("README.md", "tokens.json", "componentes.md",
                    "referencias.md", "tutorial.md"):
        if not (pasta / arquivo).is_file():
            erros.append(f"falta {arquivo} em {item['pasta']}")

for categoria in ("Old", "New", "Profissional", "General"):
    base = RAIZ / "Bibliotecas" / categoria
    for pasta in sorted(p for p in base.iterdir() if p.is_dir()):
        rel = pasta.relative_to(RAIZ).as_posix()
        if rel not in pastas_catalogo:
            erros.append(f"biblioteca fora do catalogo: {rel}")

for arquivo in ("Plugin/mcp/designschool_mcp.py",
                "Plugin/cli/designschool.py", "Plugin/README.md",
                "materiais-manifest.json", "kaname-code.plugin.json",
                "Referencias/foruns-e-sites.md", "Tutoriais/README.md",
                "Fontes/arquivos/fontes.css", "Imagens/README.md",
                "Materiais/README.md", "Sons/README.md",
                "Componentes/codigo/README.md"):
    if not (RAIZ / arquivo).is_file():
        erros.append(f"falta {arquivo}")

manifesto = json.loads(
    (RAIZ / "materiais-manifest.json").read_text(encoding="utf-8"))
for item in manifesto["arquivos"]:
    caminho = RAIZ / item["caminho"]
    if not caminho.is_file():
        erros.append(f"material ausente: {item['caminho']}")
        continue
    dados = caminho.read_bytes()
    if len(dados) != item["bytes"]:
        erros.append(f"tamanho diverge: {item['caminho']}")
    if hashlib.sha256(dados).hexdigest() != item["sha256"]:
        erros.append(f"sha256 diverge: {item['caminho']}")

link_re = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
for md in RAIZ.rglob("*.md"):
    texto = md.read_text(encoding="utf-8")
    for alvo in link_re.findall(texto):
        alvo = alvo.split("#")[0].strip()
        if not alvo or alvo.startswith(("http://", "https://", "mailto:")):
            continue
        if not (md.parent / alvo).exists():
            erros.append(f"link quebrado em {md.relative_to(RAIZ)}: {alvo}")

if erros:
    print("DesignSchool: %d problema(s)" % len(erros))
    for erro in erros:
        print(" -", erro)
    sys.exit(1)
print("DesignSchool: catalogo com %d bibliotecas, %d materiais, "
      "links internos OK." % (len(catalogo["bibliotecas"]),
                              len(manifesto["arquivos"])))
