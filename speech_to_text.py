import os
import speech_recognition as sr


def transcribe_wav(path: str) -> str:
    """Transcribe a WAV file using Google's free Web Speech API via SpeechRecognition.

    Notes:
    - The script looks for `sample.wav` in the same folder by default.
    - Google's API requires internet but no API key for basic use (quota limits apply).
    """
    r = sr.Recognizer()
    with sr.AudioFile(path) as src:
        audio = r.record(src)
    try:
        return r.recognize_google(audio)
    except sr.RequestError:
        return "ERROR: API unavailable or network problem."
    except sr.UnknownValueError:
        return "ERROR: Could not understand audio."


if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    audio_file = os.path.join(script_dir, "sample.wav")

    if not os.path.exists(audio_file):
        print("No sample.wav found in the project folder.")
        print(f"Place a WAV file named sample.wav next to this script:\n  {audio_file}")
    else:
        print("Transcribing... (this may take a few seconds)")
        result = transcribe_wav(audio_file)
        print("\nTranscription result:\n")
        print(result)
