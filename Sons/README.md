# Efeitos sonoros de interface

Sons sintetizados pelo DesignSchool (WAV 44.1kHz mono, uso livre). Volume baixo por padrão; som só em ação confirmada e sempre com opção de desligar.

| Arquivo | Uso |
|---|---|
| `abrir.wav` | Abrir folha ou menu |
| `bolha.wav` | Subir de nível leve / bolha |
| `brilho.wav` | Brilho mágico / conquista |
| `clique.wav` | Toque curto de botão |
| `coracao.wav` | Favoritar / curtir |
| `digitacao.wav` | Teclado / terminal |
| `erro.wav` | Erro gentil, sem punição |
| `fechar.wav` | Fechar folha ou menu |
| `glitch.wav` | Efeito glitch / susto |
| `moeda.wav` | Recompensa / compra |
| `nivel.wav` | Subiu de nível |
| `notificacao.wav` | Aviso novo |
| `obturador.wav` | Foto tirada |
| `pop.wav` | Confirmação fofa |
| `sucesso.wav` | Tarefa concluída |
| `whoosh.wav` | Transição de tela |

## Uso na web

```js
const som = new Audio("Sons/pop.wav");
som.volume = 0.5;
som.play();
```

## Uso no Roblox

Suba o `.wav` como asset de áudio do seu criador e toque com um
`Sound` em `SoundService`; respeite as regras de áudio da plataforma.
