# BioSignal Lab
# Introduction to ECG Signals
from scipy.signal import find_peaks
import numpy as np
import matplotlib.pyplot as plt
fs=250
duration=5
time = np.arange(0, duration, 1/fs)
ecg=np.zeros(len(time))
for beat in np.arange(0.5,duration,1):
# P wave
    ecg += 0.15 * np.exp(-((time - (beat - 0.20)) / 0.04)**2)

    # Q wave
    ecg -= 0.10 * np.exp(-((time - (beat - 0.04)) / 0.015)**2)

    # R wave
    ecg += 1.00 * np.exp(-((time - beat) / 0.02)**2)

    # S wave
    ecg -= 0.25 * np.exp(-((time - (beat + 0.04)) / 0.015)**2)

    # T wave
    ecg += 0.35 * np.exp(-((time - (beat + 0.25)) / 0.08)**2)

peaks, properties = find_peaks(ecg, height=0.5, distance=150)
print("R peak positions:", peaks)
print("R peak times:", time[peaks])

rr_intervals = np.diff(time[peaks])
average_rr = np.mean(rr_intervals)
heart_rate = 60 / average_rr
print("RR Intervals:", rr_intervals)
print("Average RR Interval:", average_rr, "seconds")
print("Heart Rate:", heart_rate, "BPM")

# Plot ECG
plt.figure(figsize=(12, 4))
plt.plot(time, ecg)
plt.plot(time[peaks], ecg[peaks], "ro", label="Detected R peaks")
plt.legend()
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude (arbitrary units)")
plt.title("Simulated ECG Signal")
plt.grid(True)
plt.show()

