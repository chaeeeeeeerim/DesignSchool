# AGENTS.md - regras do DesignSchool para agentes

Este repositório e um banco de design para agentes de código e humanos.
Ao trabalhar aqui ou usando daqui:

## Usando o banco

1. Identifique o estilo pedido e localize a biblioteca em `Bibliotecas/`
   (ou pelo `catalogo.json`). Se o pedido for vago, use
   `Skills/escolher-estilo/SKILL.md` antes de desenhar qualquer coisa.
2. Leia o README da biblioteca e o `GUIA.md` se existir. Aplique
   princípios, assinatura visual e regras de quando evitar.
3. Não misture bibliotecas (ex.: OldRoblox com ActualRoblox, Material com
   HIG) sem declarar a mistura e o motivo.
4. Componente novo segue `Componentes/` (anatomia e estados); cor, raio e
   espaçamento vem de tokens, não de valor solto repetido.
5. Termine revisando com `Skills/revisar-ui/SKILL.md` e
   `Acessibilidade/README.md`. Liste o que aplicou de cada princípio.
6. Vidro com refração real na web (Liquid Glass que entorta o fundo, não
   só blur) segue `Skills/liquid-glass/SKILL.md`, com o renderizador
   vendorizado na própria pasta da skill. Vidro só em controle flutuante
   e poucos elementos: em aparelho fraco (celular de entrada, projetor)
   o WebGL/ray tracing pesa, então fallback blur/transparência e
   `prefers-reduced-motion`/`prefers-reduced-transparency` são
   obrigatórios.

## Contribuindo com o banco

- Biblioteca nova: pasta CamelCase na categoria certa (`Old`, `New`,
  `Profissional`, `General`), README a partir de `Modelos/biblioteca.md`,
  entrada em `catalogo.json`, validação com
  `python3 Ferramentas/validar_catalogo.py`.
- Não commitar fonte, ícone ou asset proprietário (SF, Google Sans,
  Builder Sans, SF Symbols, logos). Catalogar e apontar para a fonte
  oficial, com a licença anotada.
- Exemplo de código precisa rodar ou ser marcado como trecho ilustrativo.
- Português nos guias; nomes de pasta de biblioteca em CamelCase sem acento.
- Sem emoji na interface dos exemplos; ícone desenhado ou de conjunto aberto.

## Materiais reais (v0.2)

- Toda biblioteca tem `tokens.json`, `componentes.md`, `referencias.md`
  e `tutorial.md`; leia os quatro antes de construir.
- Use os arquivos reais: fontes de `Fontes/arquivos/` (com licença),
  pranchas de `Imagens/referencia/`, texturas de `Materiais/texturas/`,
  sons de `Sons/`, ícones de `Icones/svg/`.
- Componente novo nasce em `Componentes/codigo/` na stack pedida.
- Agente com MCP usa as ferramentas `designschool`; sem MCP, a CLI
  `Plugin/cli/designschool.py`.
- Ao adicionar material binário, atualize `materiais-manifest.json`
  (caminho, bytes, sha256) e rode o validador.
