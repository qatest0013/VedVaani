from scipy.io.wavfile import write

from voice.voice_engine import speak

audio = speak("Welcome to Ved Vaani.")

# Convert Torch tensor to NumPy
audio = audio.cpu().numpy()

write(
    "output/audio/test.wav",
    24000,
    audio
)

print("Voice generated successfully!")