```
                                    __  __              
 __      _____  __ _| |_| |__   ___ _ __ 
 \ \ /\ / / _ \/ _` | __| '_ \ / _ \ '__|
  \ V  V /  __/ (_| | |_| | | |  __/ |   
   \_/\_/ \___|\__,_|\__|_| |_|\___|_|   
```

# wheather

Previsao do tempo direto no terminal, estilo **neofetch**.

```
     .--.      Londrina, BR
  .-(    ).    Agora: Trovoada       23°C  68%
 (___.__)__)   00h:   Trovoada       22°C  80%
   /_/ /_/     01h:   Trovoada       21°C  85%
    ⚡  ⚡       02h:   Trovoada       21°C  88%
               03h:   Pancadas leves 21°C  83%
               04h:   Nublado        21°C  70%
```

---

## O que faz

Abre o terminal, digita `wheather`, e em menos de 3 segundos voce sabe se vai chover.

- ASCII art do clima atual (sol, nuvem, chuva, trovoada, neve, noite)
- Previsao hora a hora com temperatura e probabilidade de chuva
- Cores ANSI que mudam conforme o clima
- Funciona offline — mostra ultimo cache quando sem internet
- Localizacao detectada automaticamente por IP
- Coordenadas encriptadas localmente (Fernet/AES-256)

---

## Instalacao

**Requisitos:** Python 3.10+

```bash
git clone https://github.com/asm444/weather-cli.git
cd weather-cli
chmod +x install.sh
./install.sh
```

Isso cria um venv isolado em `~/.local/share/wheather/` e um wrapper em `~/.local/bin/wheather`.

Certifique-se de que `~/.local/bin` esta no seu `$PATH`.

**Instalacao manual (dev):**

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m wheather.wheather
```

---

## Uso

```bash
wheather                        # previsao das proximas 6 horas
wheather --hours 12             # proximas 12 horas
wheather --no-color             # sem cores ANSI
wheather --refresh-location     # forca re-detectar localizacao
```

---

## Como funciona

```
                    ┌──────────────┐
                    │   wheather   │  entry point
                    └──────┬───────┘
                           │
              ┌────────────┼────────────┐
              │            │            │
        ┌─────▼─────┐ ┌───▼───┐ ┌─────▼─────┐
        │   api.py   │ │crypto │ │ display.py │
        │            │ │  .py  │ │            │
        └─────┬──────┘ └───┬───┘ └─────┬──────┘
              │            │            │
     ┌────────▼──┐    ┌────▼────┐  ┌───▼──────────┐
     │ ipapi.co  │    │ .secret │  │ weather_codes │
     │ Open-Meteo│    │  Fernet │  │  ASCII art    │
     └───────────┘    └─────────┘  └──────────────-┘
```

1. **Primeira execucao**: detecta localizacao por IP (HTTPS), encripta e salva
2. **Execucoes seguintes**: carrega localizacao do cache encriptado
3. **Busca previsao**: Open-Meteo API (gratuita, sem chave)
4. **Offline**: mostra ultimo cache com banner `[OFFLINE - dados de HH:MM]`
5. **Sem cache e sem internet**: avisa que precisa de conexao

---

## Seguranca

A localizacao do usuario e dado sensivel. O wheather trata isso a serio:

| Camada | Protecao |
|--------|----------|
| **Encriptacao** | Fernet (AES-128-CBC + HMAC-SHA256) |
| **Chave** | Derivada via PBKDF2 de segredo aleatorio de 32 bytes |
| **Segredo** | `~/.config/wheather/.secret` — permissao `0400`, gerado na primeira execucao |
| **Arquivos** | `location.enc` e `cache.enc` com permissao `0600` |
| **Diretorio** | `~/.config/wheather/` com permissao `0700` |
| **Rede** | Geolocalizacao via HTTPS (ipapi.co) |
| **Precisao** | Coordenadas arredondadas na request ao Open-Meteo (~11km) |
| **Anti-symlink** | `O_NOFOLLOW` + verificacao `lstat()` em toda operacao de arquivo |
| **Escrita** | Atomica via temp file + rename (sem race condition) |

**O que NAO protege:** a cidade aparece no output do terminal. Se alguem esta olhando sua tela ou capturando o terminal, o nome da cidade e visivel.

---

## Estrutura

```
wheather/
  wheather.py         # entry point — orquestra tudo
  config.py           # paths, constantes, parsing de args
  crypto.py           # Fernet encrypt/decrypt + segredo aleatorio
  api.py              # chamadas Open-Meteo e ipapi.co
  cache.py            # cache offline encriptado
  weather_codes.py    # WMO codes → descricao + ASCII art + cor
  display.py          # formatacao estilo neofetch
tests/
  test_*.py           # 38 testes (unitarios + seguranca)
install.sh            # instalacao automatica
```

---

## ASCII art por clima

```
    \   /         .  *          .--.           .--.           .--.     
     .-.       .  *          .-(    ).      .-(    ).      .-(    ).   
  ― (   ) ―      ☾        (___.__)__)    (___.__)__)    (___.__)__)  
     `-'      *      .      ,  ,  ,       /  /  /  /      /_/ /_/    
    /   \        .    *                  /  /  /  /        ⚡  ⚡     
                                                                      
   Sol       Noite       Garoa         Chuva       Trovoada    
```

---

## Dados

- **Clima**: [Open-Meteo](https://open-meteo.com/) — API gratuita, sem chave, codigos WMO
- **Geolocalizacao**: [ipapi.co](https://ipapi.co/) — HTTPS, sem chave, limite 1000/dia

---

## Licenca

MIT
