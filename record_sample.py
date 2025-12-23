import sounddevice as sd
from scipy.io.wavfile import write

fs = 16000
seconds = 5

print("Recording... Speak now.")
recording = sd.rec(int(seconds * fs), samplerate=fs, channels=1)
sd.wait()

# Save as 16-bit PCM WAV
import numpy as np
data = np.squeeze(recording)
# normalize and convert to int16
data = (data * 32767).astype('int16')
write('sample.wav', fs, data)
print("Saved as sample.wav")
