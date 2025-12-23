# SpeechToTextProject

Minimal speech tools: record audio, convert text→speech, transcribe audio.

Files

- `speech_to_text.py` — transcribes `sample.wav` (uses `SpeechRecognition` / Google Web Speech API).
- `record_sample.py` — records ~5s from the default microphone and writes `sample.wav`.
- `text_to_speech.py` — converts text to audio (offline `pyttsx3` or `gTTS`).
- `requirements.txt` — Python dependencies.

Prerequisites

- Python 3.8+ installed.
- On Windows: speakers/microphone available for recording and playback.
- (Optional) `ffmpeg` if you need audio conversions.

Quick start (PowerShell)

1. Open PowerShell and change into the project folder:

```powershell
cd "E:\Workspace\SPEECH RECOGNITION SYSTEM\SpeechToTextProject"
```

2. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

3. Record a short sample (creates `sample.wav`):

```powershell
# Records ~5 seconds and saves sample.wav
python record_sample.py
```

4. Transcribe `sample.wav`:

```powershell
python speech_to_text.py
```

5. Convert text into audio (examples):

```powershell
# Offline Windows voice -> WAV (random available voice)
python text_to_speech.py --text "Hello from AI voice" --out hello.wav

# Use Google TTS -> MP3
python text_to_speech.py --text-file message.txt --engine gtts --out message.mp3

# List available offline voices
python text_to_speech.py --list-voices
```

Tips & notes

- Keep the audio file named `sample.wav` in this folder so `speech_to_text.py` finds it automatically.
- `speech_to_text.py` uses the free Google recognizer (internet required and limited quota).
- If `record_sample.py` produces a WAV in a different folder, move it here or run the script from this folder.
- If you prefer higher-quality/cloud voices (ElevenLabs, Azure, Google Cloud), those require API keys — I can add an example if you want.

Saving transcriptions

- To save the transcription output to a file, run the script and redirect output, for example:

```powershell
python speech_to_text.py > transcription.txt
```

If you want a one-line explanation to share:

> Keep the Python script and the audio file in the same folder so the script can find `sample.wav` with a simple filename.

Troubleshooting

- "No sample.wav found": ensure `sample.wav` exists in this folder or pass a full path in the script.
- Recording fails: check microphone permissions and that `sounddevice` supports your audio driver.
- TTS issues: `pyttsx3` uses system voices (Windows SAPI); `gTTS` needs internet.

Contact

If you want, I can add: automatic transcription save, support for MP3 input, or cloud TTS examples.
