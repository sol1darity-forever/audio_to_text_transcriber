import os
import yt_dlp
import whisper

# makes sure ffmpeg is found
os.environ["PATH"] += os.pathsep + '/opt/homebrew/bin'

# the podcast url
podcast_url = 'https://radio.nrk.no/podkast/kommentert/l_894bb43a-97e6-47c3-8bb4-3a97e627c3a6'
output_file = 'podcast_audio.mp3'

# downloading the audio using yt-dlp
print('Downloading podcast audio...')
ydl_opts = {
    "format": "bestaudio/best",
    "outtmpl": output_file,
    "quiet": False,
    "postprocessors": [{
        "key": "FFmpegExtractAudio",
        "preferredcodec": "mp3",
        "preferredquality": "192",
    }]
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([podcast_url])

print(f"Audio downloaded as {output_file}")

# Load Whisper model
print("Loading Whisper model (this may take a bit the first time")
model = whisper.load_model("small")

# Transcribe the audio
print("Transcribing the audio file...")
result = model.transcribe(output_file, language="no")

with open("transcript.txt", "w", encoding="utf-8") as f:
    f.write(result["text"])

print("Transcription completed! The text is saved in 'transcript.txt'")