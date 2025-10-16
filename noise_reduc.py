# import numpy as np
# import librosa
# import soundfile as sf
# import scipy.signal as sps
# import matplotlib.pyplot as plt
# import os
# import noisereduce as nr


# # === Load audio ===
# filename = r"C:\Users\dell\Desktop\Noise_reduc\audio_examples\p232_006.wav" 
#  # update if needed
# print(" Loading audio...")
# y, sr = librosa.load(filename, sr=None)
# print(f"Sample rate: {sr} Hz | Duration: {len(y)/sr:.2f} seconds")

# # === Step 1: Pre-filtering (bandpass 60–9000 Hz) ===
# low_cutoff, high_cutoff = 60, 9000
# b, a = sps.butter(5, [low_cutoff/(sr/2), high_cutoff/(sr/2)], btype='band')
# y_filtered = sps.filtfilt(b, a, y)

# # === Step 2: Automatic noise sample detection ===
# # Take the quietest 10 % of frames as noise
# frame_len = int(0.05 * sr)
# energy = np.array([np.sum(np.abs(y_filtered[i:i+frame_len])) 
#                    for i in range(0, len(y_filtered)-frame_len, frame_len)])
# threshold = np.percentile(energy, 10)
# noise_indices = np.where(energy < threshold)[0]
# noise_profile = np.concatenate(
#     [y_filtered[i*frame_len:(i+1)*frame_len] for i in noise_indices]
# )

# print("Noise profile estimated automatically...")

# # === Step 3: Spectral gating noise reduction ===
# print("Applying adaptive noise reduction...")
# clean_stage1 = nr.reduce_noise(
#     y=y_filtered,
#     y_noise=noise_profile,
#     sr=sr,
#     prop_decrease=1.0,   # stronger reduction
#     stationary=False     # adaptive for changing noise
# )

# # === Step 4: Advanced Wiener filter ===
# def advanced_wiener(signal, win_len=1024, alpha=0.98):
#     stft = librosa.stft(signal, n_fft=win_len)
#     mag, phase = np.abs(stft), np.angle(stft)
#     noise_ps = np.mean(mag[:, :5]**2, axis=1, keepdims=True)
#     post_snr = np.maximum((mag**2 / noise_ps) - 1, 0)
#     gain = post_snr / (post_snr + 1)
#     gain = alpha * gain + (1 - alpha)
#     enhanced = librosa.istft(gain * mag * np.exp(1j * phase))
#     return enhanced

# print("Enhancing teacher’s voice clarity...")
# enhanced_audio = advanced_wiener(clean_stage1)

# # === Step 5: Voice-activity–based normalization ===
# rms = librosa.feature.rms(y=enhanced_audio)
# voice_mask = rms[0] > np.percentile(rms, 40)
# mean_rms = np.mean(rms[0][voice_mask])
# target_level = 0.03 / mean_rms
# enhanced_audio = enhanced_audio * target_level
# enhanced_audio = np.clip(enhanced_audio, -1, 1)

# # === Step 6: Save output ===
# output_path = os.path.join(os.path.dirname(filename), "clean_enhanced_output_v2.wav")
# sf.write(output_path, enhanced_audio, sr)
# print(f"Task 1 complete! Clean file saved → {output_path}")

# # === Optional: Plot comparison ===
# plt.figure(figsize=(12, 6))
# plt.subplot(2, 1, 1)
# plt.title("Before Cleaning")
# plt.plot(y, color='gray')
# plt.subplot(2, 1, 2)
# plt.title("After Noise Reduction + Enhancement")
# plt.plot(enhanced_audio, color='blue')
# plt.tight_layout()
# plt.show()



















# # Libraries
# # !pip install pydub noisereduce scipy matplotlib

# import noisereduce as nr
# from pydub import AudioSegment
# from scipy.io import wavfile
# import numpy as np
# import io
# import matplotlib.pyplot as plt
# from scipy.signal import butter, lfilter
# from google.colab import files

# uploaded = files.upload()

# def butter_bandpass(lowcut, highcut, fs, order=5):
#     nyq = 0.5 * fs
#     low = lowcut / nyq
#     high = highcut / nyq
#     b, a = butter(order, [low, high], btype='band')
#     return b, a

# def butter_bandpass_filter(data, lowcut, highcut, fs, order=5):
#     b, a = butter_bandpass(lowcut, highcut, fs, order=order)
#     y = lfilter(b, a, data)
#     return y



# filename = list(uploaded.keys())[0]
# audio = Audiosegment.from_file(io.BytesIO(uploaded[filename]))
# audio = audio.set_channels(1)
# audio.export("temp.wav",format="wav")
# rate, data = wavfile.read("temp.wav")
# reduced_noise = nr.reduce_noise(y=data, sr=rate)
# lowcut = 500.0
# highcut = 3000.0
# filtered_audio = butter_bandpass_filter(reduced_noise, lowcut, highcut, rate, order=6)
# amplification_factor = 5
# amplified_audio = filtered_audio * amplification_factor
# amplified_audio = np.clip(amplify_audio ,32768, -32767)
# plt.figure(figsize=(15, 8))
# plt.subplot(3, 1, 1)
# plt.plot(data.astype(np.int16))





# plt.subplot(3, 1, 1)
# plt.plot(data, color='blue')
# plt.title('Original Audio Signal')
# plt.xlabel('Sample')
# plt.ylabel('Amplitude')

# plt.subplot(3, 1, 2)
# plt.plot(filtered_audio)
# plt.title('Noise Reduced & Filtered Audio Signal')
# plt.xlabel('Sample')
# plt.ylabel('Amplitude')

# plt.subplot(3, 1, 3)
# plt.plot(amplified_audio, color='red')
# plt.title('Amplified Audio Signal')
# plt.xlabel('Sample')
# plt.ylabel('Amplitude')

# plt.tight_layout()
# plt.show()

# wavfile.write('cleaned_filtered_amplified_audio.wav', rate, amplified_audio)
# files.download('cleaned_filtered_amplified_audio.wav')












import numpy as np
import librosa
import soundfile as sf
import scipy.signal as sps
import matplotlib.pyplot as plt
import os
import noisereduce as nr
from scipy.io import wavfile
from pydub import AudioSegment

# # === USER CONFIG ===
# filename = r"C:\Users\dell\Desktop\Noise_reduc\audio_examples\schoolsounds-75400.wav"  # Change if needed
filename=r"C:\Users\dell\Desktop\Noise_reduc\audio_examples\p232_006.wav"
print("Loading audio...")
audio = AudioSegment.from_file(filename)
audio = audio.set_channels(1)
audio.export("temp.wav", format="wav")

rate, data = wavfile.read("temp.wav")
data = data.astype(np.float32)

print(f"Sample rate: {rate} Hz | Duration: {len(data)/rate:.2f} seconds")

# === Step 1: Noise Reduction ===
print("Applying noise reduction...")
reduced_noise = nr.reduce_noise(y=data, sr=rate)

# === Step 2: Bandpass Filter (500–3000 Hz for clarity) ===
def butter_bandpass(lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = lowcut / nyq
    high = highcut / nyq
    b, a = sps.butter(order, [low, high], btype='band')
    return b, a

def butter_bandpass_filter(data, lowcut, highcut, fs, order=5):
    b, a = butter_bandpass(lowcut, highcut, fs, order=order)
    y = sps.lfilter(b, a, data)
    return y

lowcut = 500.0
highcut = 3000.0
filtered_audio = butter_bandpass_filter(reduced_noise, lowcut, highcut, rate, order=6)

# === Step 3: Amplification ===
amplification_factor = 5.0
amplified_audio = filtered_audio * amplification_factor
amplified_audio = np.clip(amplified_audio, -32767, 32767).astype(np.int16)

# === Step 4: Save Output ===
output_path = os.path.join(os.path.dirname(filename), "cleaned_filtered_amplified_audio.wav")
wavfile.write(output_path, rate, amplified_audio)
print(f"Processing complete! Cleaned file saved → {output_path}")

# === Step 5: Visualization ===
plt.figure(figsize=(15, 8))

plt.subplot(3, 1, 1)
plt.plot(data, color='blue')
plt.title('Original Audio Signal')
plt.xlabel('Sample')
plt.ylabel('Amplitude')

plt.subplot(3, 1, 2)
plt.plot(filtered_audio, color='green')
plt.title('Noise Reduced & Filtered Audio Signal')
plt.xlabel('Sample')
plt.ylabel('Amplitude')

plt.subplot(3, 1, 3)
plt.plot(amplified_audio, color='red')
plt.title('Amplified Audio Signal')
plt.xlabel('Sample')
plt.ylabel('Amplitude')

plt.tight_layout()
plt.show()
