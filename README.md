Podcast Transcriber

This is a simple Python tool that downloads and transcribes any podcast episode into text. It uses yt-dlp to download the audio file and OpenAI Whisper to convert the speech into written text. Everything runs locally on your computer, so you don’t need any API keys or cloud services.
I built this project because I often wanted to read or analyze what was said in podcasts without having to listen through entire episodes. It’s also useful for language learners or researchers who want to study spoken material in more detail.
To use it, you just paste a podcast link into the script, run it, and it will automatically download the audio, transcribe it, and save the text to a file. The transcription can take a while depending on the length of the episode and your computer’s performance.

Requirements
	•	Python 3.9 or newer
	•	FFmpeg
	•	yt-dlp
	•	openai-whisper
	•	torch
	•	torchaudio
	•	tqdm

Install dependencies with:
  brew install ffmpeg
  pip install yt-dlp openai-whisper torch torchaudio tqdm

Usage:
Clone the repository, open the Python file, and paste your podcast link where indicated:
  podcast_url = "https://example.com/your-podcast-link"

Run the script:
   python transcribe_podcast.py
