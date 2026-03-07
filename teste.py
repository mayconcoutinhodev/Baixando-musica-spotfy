from yt_dlp import YoutubeDL
from pathlib import Path

base = Path(__file__).parent
ffmpeg_path = base / "ffmpeg" / "bin"

ydl_opts = {
    'format': 'bestaudio/best',
    'extractaudio': True,
    'audioformat': 'mp3',
    'audioquality': '0',
    'outtmpl': 'musicas/%(title)s.%(ext)s',
    'default_search': 'ytsearch1:',
    'ffmpeg_location': str(ffmpeg_path),
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '0',
    }],
}

with YoutubeDL(ydl_opts) as ydl:
    with open("lista.txt", encoding="utf-8") as f:
        for musica in f:
            musica = musica.strip()
            if musica:
                ydl.download([musica])
