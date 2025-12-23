"""text_to_speech.py

Convert text to audio using either pyttsx3 (offline Windows SAPI voices)
or gTTS (Google TTS -> MP3). Choose a random voice when using pyttsx3.

Usage examples:

# Use default offline engine (pyttsx3) and save WAV
python text_to_speech.py --text "Hello world" --out tts.wav

# Use gTTS and save MP3
python text_to_speech.py --text-file message.txt --engine gtts --out tts.mp3

# List available pyttsx3 voices (useful on Windows)
python text_to_speech.py --list-voices

"""
import argparse
import os
import random


def engine_pyttsx3(text: str, out_path: str, choose_random=True):
    import pyttsx3

    e = pyttsx3.init()
    voices = e.getProperty('voices')
    if not voices:
        raise RuntimeError('No pyttsx3 voices available on this system.')

    if choose_random:
        v = random.choice(voices)
    else:
        v = voices[0]

    # Set voice
    e.setProperty('voice', v.id)

    # Save to file (pyttsx3 typically writes WAV on Windows SAPI)
    e.save_to_file(text, out_path)
    e.runAndWait()
    return v.name


def list_pyttsx3_voices():
    import pyttsx3
    e = pyttsx3.init()
    voices = e.getProperty('voices')
    out = []
    for i, v in enumerate(voices):
        out.append((i, v.id, getattr(v, 'name', ''), getattr(v, 'languages', None)))
    return out


def engine_gtts(text: str, out_path: str, lang='en'):
    from gtts import gTTS
    tts = gTTS(text=text, lang=lang)
    tts.save(out_path)
    return f'gTTS ({lang})'


def main():
    p = argparse.ArgumentParser(description='Convert text to speech (pyttsx3 or gTTS)')
    group = p.add_mutually_exclusive_group(required=False)
    group.add_argument('--text', '-t', help='Text to speak (quoted)')
    group.add_argument('--text-file', '-f', help='Path to text file to read')
    p.add_argument('--engine', '-e', choices=['pyttsx3', 'gtts'], default='pyttsx3', help='TTS engine')
    p.add_argument('--out', '-o', default='tts_output.wav', help='Output audio path')
    p.add_argument('--list-voices', action='store_true', help='List available pyttsx3 voices and exit')
    p.add_argument('--lang', default='en', help='Language for gTTS (default: en)')
    p.add_argument('--no-random-voice', dest='random_voice', action='store_false', help="Don't pick a random pyttsx3 voice")

    args = p.parse_args()

    if args.list_voices:
        try:
            voices = list_pyttsx3_voices()
            print('Available pyttsx3 voices:')
            for i, vid, name, langs in voices:
                print(f'{i}: name={name} id={vid} langs={langs}')
        except Exception as ex:
            print('Error listing voices:', ex)
        return

    if not args.text and not args.text_file:
        # interactive prompt
        args.text = input('Enter text to convert to speech: ').strip()

    if args.text_file:
        if not os.path.exists(args.text_file):
            print('Text file not found:', args.text_file)
            return
        with open(args.text_file, 'r', encoding='utf-8') as fh:
            text = fh.read()
    else:
        text = args.text

    if not text:
        print('No text provided.')
        return

    out_path = args.out
    engine_used = None
    try:
        if args.engine == 'pyttsx3':
            engine_used = engine_pyttsx3(text, out_path, choose_random=args.random_voice)
        else:
            engine_used = engine_gtts(text, out_path, lang=args.lang)
    except Exception as ex:
        print('Error generating TTS:', ex)
        return

    print(f'Wrote audio to: {out_path} (engine: {args.engine} — {engine_used})')


if __name__ == '__main__':
    main()
