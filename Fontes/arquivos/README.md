# Fontes — arquivos reais

Arquivos `.ttf` de verdade nesta pasta, baixados do repositório oficial do Google Fonts, todos sob SIL Open Font License 1.1 (licença de cada família em `LICENCA-<Familia>.txt` ao lado). Fonte proprietária (SF Pro, Google Sans, Builder Sans, Segoe UI) não é redistribuída: use a alternativa aberta indicada.

| Arquivo | Família | Licença | Usar em |
|---|---|---|---|
| `Inter-Variavel.ttf` | Inter | OFL 1.1 | Apple Design (alternativa aberta), UI geral, dashboard |
| `Roboto-Variavel.ttf` | Roboto | OFL 1.1 | Google Design / Material, Android |
| `Montserrat-Variavel.ttf` | Montserrat | OFL 1.1 | Actual Roblox (alternativa), títulos geométricos |
| `Nunito-Variavel.ttf` | Nunito | OFL 1.1 | Cute/Kawaii, Claymorphism, diário |
| `IBMPlexSans-Variavel.ttf` | IBM Plex Sans | OFL 1.1 | IBM Carbon |
| `JetBrainsMono-Variavel.ttf` | JetBrains Mono | OFL 1.1 | Código, terminal, Pixel/Arcade |
| `SpaceGrotesk-Variavel.ttf` | Space Grotesk | OFL 1.1 | Neo-Brutalismo, Gaming, Y2K |
| `Arimo-Variavel.ttf` | Arimo | OFL 1.1 | Old Roblox/Old Google (métrica do Arial) |
| `OpenSans-Variavel.ttf` | Open Sans | OFL 1.1 | Frutiger Aero, Atlassian, Adobe, Fluent (alternativa) |
| `Poppins-Regular.ttf` | Poppins Regular | OFL 1.1 | E-commerce, títulos redondos |
| `Poppins-Bold.ttf` | Poppins Bold | OFL 1.1 | E-commerce, títulos redondos |
| `Lato-Regular.ttf` | Lato Regular | OFL 1.1 | Flat Design, web corporativa |
| `Lato-Bold.ttf` | Lato Bold | OFL 1.1 | Flat Design, web corporativa |
| `PlayfairDisplay-Variavel.ttf` | Playfair Display | OFL 1.1 | Skeuomorphism, editorial |
| `Quicksand-Variavel.ttf` | Quicksand | OFL 1.1 | Cute/Kawaii, infantil |
| `Rubik-Variavel.ttf` | Rubik | OFL 1.1 | Mobile UI, fintech |

## Como usar na web

```html
<link rel="stylesheet" href="Fontes/arquivos/fontes.css">
```

Depois: `font-family: "Inter", system-ui, sans-serif;` e peso variável com `font-weight: 100..900` nas famílias variáveis.

## Como usar no celular / Termux / Roblox

- Android/Termux: copie o `.ttf` para a pasta de fontes do app.
- Roblox: fonte customizada entra como asset do criador; para UI clássica use `Enum.Font.ArialBold`, para a atual `MontserratBold` quando disponível, senão a alternativa dos tokens.
- Expo/React Native: `expo-font` carregando o arquivo local.

Espécime visual: abra `especime.html` no navegador.
