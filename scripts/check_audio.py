import soundfile as sf

vibrato_path = "audio/vocal_vibrato.wav"
no_vibrato_path = "audio/vocal_no_vibrato.wav"

vib_audio, vib_sr = sf.read(vibrato_path)
novib_audio, novib_sr = sf.read(no_vibrato_path)

print("Vibrato audio shape:", vib_audio.shape)
print("Vibrato sample rate:", vib_sr)

print("No-vibrato audio shape:", novib_audio.shape)
print("No-vibrato sample rate:", novib_sr)