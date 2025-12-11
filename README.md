# 🎵 AudioSpeed Bot

Un bot Telegram veloce e intuitivo per modificare la velocità di riproduzione dei file audio MP3 in tempo reale.

## ✨ Caratteristiche

- 📥 **Caricamento rapido**: Scarica i tuoi file audio MP3 con barra di avanzamento in tempo reale
- ⚡ **Velocità multiple**: Modifica la velocità di riproduzione con un click
  - x1.5 (velocità moderata)
  - x2.0 (velocità elevata)
- 🎧 **Alta qualità**: Mantiene la qualità dell'audio durante la conversione
- 🔄 **Conversione istantanea**: Processa gli audio in modo efficiente
- 💬 **Interfaccia intuitiva**: Bot user-friendly con pulsanti inline

## 🚀 Come iniziare

### Prerequisiti

- Python 3.8+
- FFmpeg (per l'elaborazione audio)
- Credenziali Telegram Bot (API ID, API HASH, BOT TOKEN)

### Installazione

1. **Clona la repository**
   ```bash
   git clone https://github.com/username/AudioSpeed-Bot.git
   cd AudioSpeed-Bot
   ```

2. **Installa le dipendenze**
   ```bash
   pip install -r requirements.txt
   ```

3. **Installa FFmpeg**
   - **Windows**: Scarica da [ffmpeg.org](https://ffmpeg.org/download.html) o usa `choco install ffmpeg`
   - **macOS**: `brew install ffmpeg`
   - **Linux**: `sudo apt-get install ffmpeg`

4. **Configura le credenziali**
   
   Copia il file `.env.example` in `.env`:
   ```bash
   cp .env.example .env
   ```
   
   Modifica il file `.env` e inserisci le tue credenziali:
   ```env
   API_ID=your_api_id_here
   API_HASH=your_api_hash_here
   BOT_TOKEN=your_bot_token_here
   ```
   
   **Dove ottenere le credenziali:**
   - **API_ID e API_HASH**: Visita [https://my.telegram.org/apps](https://my.telegram.org/apps)
   - **BOT_TOKEN**: Scrivi a [@BotFather](https://t.me/BotFather) su Telegram e segui le istruzioni

5. **Avvia il bot**
   ```bash
   python audio_speed.py
   ```

## 📖 Utilizzo

1. Invia il comando `/start` al bot
2. Carica un file audio in formato MP3
3. Seleziona la velocità desiderata dal menu inline
4. Scarica l'audio elaborato

## 🛠 Tecnologie Utilizzate

- *python-dotenv` - Gestione variabili d'ambiente
- `*Telethon**: Libreria Python per l'API di Telegram
- **pydub**: Libreria per l'elaborazione audio
- **FFmpeg**: Engine per la conversione e manipolazione audio
- **Python 3.8+**

## 📋 Dipendenze

- `telethon` - Client Telegram asincrono
- `pydub` - Manipolazione audio Python
- `ffmpeg` - Motore di conversione (installare separatamente)

## ⚙️ Struttura del Progetto

```
AudioSpeed-Bot/ # Script principale del bot
├── requirements.txt        # Dipendenze Python
├── .env.example           # Template file .env (copiare in .env)
├── .gitignore             # File ignorati da Git
├── README.md              # Questa documentazione
└── downloads/             # Cartella (creata automaticamente) per i file temporanei
```

## 🔒 Sicurezza

⚠️ **IMPORTANTE**: 
- **NON** hardcodare mai credenziali nel codice
- **NON** condividere il file `.env` in repository pubbliche
- Il file `.env` è automaticamente ignorato da Git (vedi `.gitignore`)
- Usa sempre variabili d'ambiente per dati sensibili
- Se accidentalmente esponi le credenziali, rigenerali immediatamente in [@BotFather](https://t.me/BotFather)
⚠️ **Attenzione**: Non condividere mai le tue credenziali (API_ID, API_HASH, BOT_TOKEN) in repository pubbliche. Usa variabili d'ambiente o file `.env` per le credenziali sensibili.

## 📝 Licenza

Questo progetto è distribuito sotto licenza MIT. Vedi il file LICENSE per i dettagli.

## 🤝 Contributi

I contributi sono benvenuti! Se hai suggerimenti o vuoi migliorare il bot:
1. Fork il progetto
2. Crea un branch per la tua feature (`git checkout -b feature/AmazingFeature`)
3. Commit le tue modifiche (`git commit -m 'Add some AmazingFeature'`)
4. Push al branch (`git push origin feature/AmazingFeature`)
5. Apri una Pull Request

## 📞 Supporto

Per segnalare bug o richiedere features, apri un'issue nella sezione Issues.

---

**Creato con ❤️ per gli amanti della musica e dell'automazione Telegram**
