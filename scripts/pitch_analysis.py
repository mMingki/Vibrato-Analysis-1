import librosa
import numpy as np

def analyze_pitch(path):
    y, sr = librosa.load(path, sr=None)  
    f0 = librosa.yin(
        y,
        fmin=80,
        fmax=1000,
        sr=sr
    )

    f0 = f0[f0 > 0]  

    return {
        "mean_pitch": np.mean(f0),
        "std_pitch": np.std(f0)
    }

vibrato = analyze_pitch("audio_preprocessed/vocal_vibrato_mono.wav")
no_vibrato = analyze_pitch("audio_preprocessed/vocal_no_vibrato_mono.wav")

print("Vibrato:", vibrato)
print("No vibrato:", no_vibrato)