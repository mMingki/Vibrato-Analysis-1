import soundfile as sf
import numpy as np
import os

INPUT_DIR = "audio"
OUTPUT_DIR = "audio_preprocessed"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def preprocess(path, out_path):
    audio, sr = sf.read(path)

    # stereo -> mono
    if audio.ndim == 2:
        audio = np.mean(audio, axis=1)

    # RMS normalization
    rms = np.sqrt(np.mean(audio**2))
    if rms > 0:
        audio = audio / rms * 0.1  # target RMS

    sf.write(out_path, audio, sr)

preprocess(
    f"{INPUT_DIR}/vocal_vibrato.wav",
    f"{OUTPUT_DIR}/vocal_vibrato_mono.wav"
)

preprocess(
    f"{INPUT_DIR}/vocal_no_vibrato.wav",
    f"{OUTPUT_DIR}/vocal_no_vibrato_mono.wav"
)

print("Preprocessing done.")