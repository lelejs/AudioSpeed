"""
AudioSpeed Bot - Telegram bot per modificare la velocità degli audio MP3

Bot che permette agli utenti di scaricare file audio, modificarne la velocità
di riproduzione (x1.5, x2.0) usando FFmpeg, e riscaricare il risultato.
"""

import asyncio
import logging
import os
import subprocess
from pathlib import Path
from typing import Dict
from dotenv import load_dotenv
from telethon import TelegramClient, events, Button

# Configurazione logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Carica variabili d'ambiente da .env
load_dotenv()

# Configurazione bot
API_ID = int(os.getenv("API_ID", "0"))
API_HASH = os.getenv("API_HASH", "")
BOT_TOKEN = os.getenv("BOT_TOKEN", "")
DOWNLOAD_DIR = Path(os.getenv("DOWNLOAD_DIR", "downloads"))

# Validazione credenziali
if not all([API_ID, API_HASH, BOT_TOKEN]):
    logger.error("Credenziali incomplete! Verifica il file .env")
    raise ValueError("Mancano le credenziali Telegram (API_ID, API_HASH, BOT_TOKEN)")

# Velocità supportate
SPEEDS: Dict[str, float] = {"x1.5": 1.5, "x2": 2.0}

# Creazione directory downloads
DOWNLOAD_DIR.mkdir(exist_ok=True)
logger.info(f"Directory download: {DOWNLOAD_DIR.absolute()}")

# Inizializzazione client
client = TelegramClient("bot", API_ID, API_HASH)

# Stato per utente (user_id -> percorso file audio)
user_audio: Dict[int, str] = {}


def is_valid_mp3(file) -> bool:
    """
    Verifica se un file è un MP3 valido controllando MIME type e estensione.

    Args:
        file: Oggetto file da Telethon

    Returns:
        bool: True se è un MP3 valido, False altrimenti
    """
    if not file:
        return False

    is_audio_mpeg = file.mime_type == "audio/mpeg"
    is_octet_stream_mp3 = (
        file.mime_type == "application/octet-stream"
        and file.name
        and file.name.lower().endswith(".mp3")
    )

    return is_audio_mpeg or is_octet_stream_mp3


def update_progress_bar(current: int, total: int, message_text: str) -> str:
    """
    Crea una barra di progressione visuale.

    Args:
        current: Byte scaricati
        total: Byte totali
        message_text: Testo del messaggio

    Returns:
        str: Messaggio con barra di progressione
    """
    percent = int(current * 100 / total) if total else 0
    bar_len = 20
    filled_len = int(bar_len * percent / 100)
    bar = "▓" * filled_len + "░" * (bar_len - filled_len)
    return f"{message_text} [{bar}] {percent}%"


@client.on(events.NewMessage(pattern="/start"))
async def start(event) -> None:
    """Handler per il comando /start."""
    logger.info(f"Utente {event.sender_id} ha avviato il bot")
    await event.respond(
        "Benvenuto su AudioSpeed!\n\n"
        "Invia un file audio MP3 e scegli la velocità di riproduzione.\n\n"
        "Velocità disponibili:\n"
        "x1.5 - Velocità moderata\n"
        "x2.0 - Velocità elevata"
    )


@client.on(events.NewMessage)
async def handle_audio(event) -> None:
    """
    Handler per i file audio. Valida e scarica i file MP3.

    Se il file non è MP3, notifica l'utente di inviare un file valido.
    """
    sender_id = event.sender_id
    file = event.message.file

    # Ignora i messaggi di testo normali
    if not file:
        return

    if not is_valid_mp3(file):
        logger.warning(f"Utente {sender_id} ha inviato un file non-MP3: {file.mime_type}")
        await event.respond("Per favore, invia un file audio MP3.")
        return

    try:
        file_name = file.name or f"audio_{sender_id}.mp3"
        file_path = str(DOWNLOAD_DIR / file_name)

        msg = await event.respond("Sto scaricando il tuo audio...")
        last_percent = -1

        # Callback per aggiornare la barra di progressione
        def progress_callback(current: int, total: int) -> None:
            """Aggiorna il messaggio con la barra di progressione."""
            nonlocal last_percent
            percent = int(current * 100 / total) if total else 0

            # Aggiorna solo ogni 5%
            if percent != last_percent and percent % 5 == 0:
                last_percent = percent
                progress_text = update_progress_bar(current, total, "Download audio:")
                asyncio.create_task(msg.edit(progress_text))

        logger.info(f"Inizio download da {sender_id}: {file_name}")
        await event.download_media(file=file_path, progress_callback=progress_callback)

        await msg.edit("Audio scaricato!")
        user_audio[sender_id] = file_path
        logger.info(f"Download completato per {sender_id}")

        await event.respond(
            "Audio ricevuto!\n\nScegli la velocità di riproduzione:",
            buttons=[
                [
                    Button.inline("x1.5", b"x1.5"),
                    Button.inline("x2.0", b"x2"),
                ]
            ],
        )

    except Exception as e:
        logger.error(f"Errore nel download per {sender_id}: {e}")
        await event.respond(f"Errore durante il download: {str(e)}")


async def process_audio_with_ffmpeg(
    input_path: str, output_path: str, speed: float
) -> bool:
    """
    Processa un file audio con FFmpeg per cambiare la velocità.

    Usa il filtro 'atempo' di FFmpeg che supporta velocità tra 0.5 e 2.0.

    Args:
        input_path: Percorso del file audio di input
        output_path: Percorso del file audio di output
        speed: Velocità di riproduzione (es. 1.5, 2.0)

    Returns:
        bool: True se successo, False altrimenti
    """
    ffmpeg_cmd = [
        "ffmpeg",
        "-y",
        "-i",
        input_path,
        "-filter:a",
        f"atempo={speed}",
        "-q:a",
        "9",
        output_path,
    ]

    try:
        logger.info(f"Avvio FFmpeg: velocità {speed}x")
        subprocess.run(ffmpeg_cmd, check=True, capture_output=True, text=True, timeout=300)
        logger.info("Elaborazione completata")
        return True
    except subprocess.TimeoutExpired:
        logger.error("Timeout FFmpeg (>300s)")
        return False
    except subprocess.CalledProcessError as e:
        logger.error(f"FFmpeg error: {e.stderr}")
        return False
    except FileNotFoundError:
        logger.error("FFmpeg non trovato. Installa FFmpeg: https://ffmpeg.org/download.html")
        return False


@client.on(events.CallbackQuery)
async def callback(event) -> None:
    """
    Handler per i pulsanti di selezione velocità.

    Processa l'audio con la velocità selezionata e lo invia all'utente.
    """
    sender_id = event.sender_id
    speed_key = event.data.decode()
    speed = SPEEDS.get(speed_key)
    audio_path = user_audio.get(sender_id)

    if not audio_path or not speed:
        logger.warning(f"Dati mancanti per {sender_id}: path={audio_path}, speed={speed}")
        await event.edit("Errore: audio o velocità non trovati.")
        return

    # Verifica che il file esista ancora
    if not Path(audio_path).exists():
        logger.error(f"File non trovato: {audio_path}")
        await event.edit("File audio non trovato.")
        user_audio.pop(sender_id, None)
        return

    try:
        out_path = audio_path.replace(".mp3", f"_{speed_key}.mp3")
        msg = await event.respond(f"Sto velocizzando il tuo audio ({speed_key})...")

        logger.info(f"Utente {sender_id} richiede velocità {speed_key}")

        # Processa l'audio
        success = await asyncio.to_thread(
            process_audio_with_ffmpeg, audio_path, out_path, speed
        )

        if not success:
            await msg.edit("Errore durante l'elaborazione. Verifica che FFmpeg sia installato.")
            logger.error(f"FFmpeg processing failed for user {sender_id}")
            return

        await msg.edit("Audio velocizzato!")

        # Invia il file elaborato
        logger.info(f"Invio audio a {sender_id}")
        await event.respond(
            f"Ecco il tuo audio velocizzato {speed_key}!\n(Elaborato con AudioSpeed Bot)",
            file=out_path,
        )

        await msg.edit("Fatto! Grazie per aver usato AudioSpeed!")

        # Pulizia file temporanei
        try:
            Path(audio_path).unlink()
            Path(out_path).unlink()
            logger.info(f"File temporanei eliminati per {sender_id}")
        except OSError:
            logger.warning(f"Impossibile eliminare file temporanei per {sender_id}")

        # Rimuovi dalla memoria
        user_audio.pop(sender_id, None)

    except Exception as e:
        logger.error(f"Errore callback per {sender_id}: {e}", exc_info=True)
        await event.edit(f"Errore: {str(e)}")


async def main() -> None:
    """Avvia il bot Telegram."""
    logger.info("AudioSpeed Bot avviato")
    logger.info(f"Bot token configurato: {BOT_TOKEN[:10]}...")

    async with client:
        logger.info("Bot connesso a Telegram")
        await client.run_until_disconnected()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Bot fermato dall'utente")
    except Exception as e:
        logger.error(f"Errore fatale: {e}", exc_info=True)
        raise
