#!/usr/bin/env python3
"""CLI do DesignSchool: listar, buscar, mostrar, tutorial, tokens,
materiais e instalar adaptadores num projeto.

Uso:
  python3 Plugin/cli/designschool.py listar [categoria]
  python3 Plugin/cli/designschool.py buscar <termo>
  python3 Plugin/cli/designschool.py mostrar <biblioteca>
  python3 Plugin/cli/designschool.py tutorial <biblioteca>
  python3 Plugin/cli/designschool.py tokens <biblioteca>
  python3 Plugin/cli/designschool.py materiais [Fontes|Imagens|Materiais|Sons]
  python3 Plugin/cli/designschool.py instalar <pasta-do-projeto>
"""
import json
import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "Plugin" / "mcp"))
import designschool_mcp as ds  # noqa: E402


def instalar(destino):
    destino = Path(destino).expanduser().resolve()
    destino.mkdir(parents=True, exist_ok=True)
    copias = [
        ("AGENTS.md", "AGENTS.md"), ("CLAUDE.md", "CLAUDE.md"),
        ("GEMINI.md", "GEMINI.md"), ("CONVENTIONS.md", "CONVENTIONS.md"),
        (".cursor/rules/design-school.mdc", ".cursor/rules/design-school.mdc"),
        (".github/muse-instructions.md", ".github/muse-instructions.md"),
        (".windsurfrules", ".windsurfrules"),
        (".muserules", ".muserules"),
        (".continue/rules/design-school.md", ".continue/rules/design-school.md"),
        (".mcp.json", ".mcp.json"),
    ]
    for origem, alvo in copias:
        fonte = RAIZ / origem
        if fonte.is_file():
            (destino / alvo).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(fonte, destino / alvo)
            print("copiado", alvo)
    for skill in ["design-school", "escolher-estilo", "revisar-ui",
                  "liquid-glass"]:
        for base in [".claude/skills", ".agents/skills"]:
            alvo = destino / base / skill
            # Copia a pasta inteira: a liquid-glass precisa dos assets,
            # das referências e da licença ao lado do SKILL.md.
            shutil.copytree(RAIZ / "Skills" / skill, alvo,
                            dirs_exist_ok=True)
            print("skill", base + "/" + skill)
    print("DesignSchool instalado em", destino)


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    comando, resto = argv[1], argv[2:]
    if comando == "listar":
        print(ds.listar_bibliotecas(resto[0] if resto else None))
    elif comando == "buscar":
        print(ds.buscar_design(" ".join(resto)))
    elif comando == "mostrar":
        print(ds.obter_biblioteca(resto[0]))
    elif comando == "tutorial":
        print(ds.obter_arquivo_da_biblioteca(resto[0], "tutorial.md"))
    elif comando == "tokens":
        print(ds.obter_arquivo_da_biblioteca(resto[0], "tokens.json"))
    elif comando == "materiais":
        print(ds.listar_materiais(resto[0] if resto else None))
    elif comando == "instalar":
        instalar(resto[0] if resto else ".")
    else:
        print("Comando desconhecido:", comando)
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
