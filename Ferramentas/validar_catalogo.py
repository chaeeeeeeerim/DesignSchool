#!/usr/bin/env python3
"""Valida catalogo.json, pastas de biblioteca e links internos."""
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
    if not (pasta / "README.md").is_file():
        erros.append(f"catalogo aponta para pasta sem README: {item['pasta']}")

for categoria in ("Old", "New", "Profissional", "General"):
    base = RAIZ / "Bibliotecas" / categoria
    for pasta in sorted(p for p in base.iterdir() if p.is_dir()):
        rel = pasta.relative_to(RAIZ).as_posix()
        if rel not in pastas_catalogo:
            erros.append(f"biblioteca fora do catalogo: {rel}")
        if not (pasta / "README.md").is_file():
            erros.append(f"biblioteca sem README: {rel}")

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
print("DesignSchool: catalogo com %d bibliotecas, links internos OK."
      % len(catalogo["bibliotecas"]))
