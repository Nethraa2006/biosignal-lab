from scipy.signal import butter, sosfiltfilt, find_peaks
import wfdb
import numpy as np
import matplotlib.pyplot as plt

# Load ECG record 101
record = wfdb.read_record(
    "physionet://mitdb/latest/101",
    layout="uniform",
    stop=21600
)

# Extract ECG signal
ecg = record.signals.values[:, 0]

# Get sampling frequency
fs = record.metadata.fs

# Create time values
time = np.arange(len(ecg)) / fs

# Design Butterworth filter
sos = butter(
    4,
    [0.5, 40],
    btype="bandpass",
    fs=fs,
    output="sos"
)

# Filter real ECG FIRST
filtered_ecg = sosfiltfilt(sos, ecg)

# Now detect R peaks
peaks, properties = find_peaks(
    filtered_ecg,
    height=0.7,
    distance=int(0.25 * fs),
    prominence=0.5
)

# Convert peak positions into seconds
peak_times = time[peaks]

print("Detected R peak positions:", peaks)
print("Detected R peak times:", peak_times)
print("Total peaks detected:", len(peaks))

print("Sampling Frequency:", fs)
print("Number of samples:", len(ecg))
print("ECG Signal:", ecg.shape)

# Load expert heartbeat annotations
ann = wfdb.read_annotations(
    "physionet://mitdb/latest/101.atr",
    start=0,
    stop=21600
)

print("Expert annotation positions:", ann.sample)
print("Expert annotation symbols:", ann.symbol)
print("Total annotations:", len(ann.sample))

# Keep only heartbeat annotations
beat_positions = []

for sample, symbol in zip(ann.sample, ann.symbol):
    if symbol != "+":
        beat_positions.append(sample)

print("Expert heartbeat positions:", beat_positions)
print("Total expert heartbeats:", len(beat_positions))

# One-to-one R-peak matching

tolerance = int(0.1 * fs)

matched_detected = []
matched = 0

for expert_peak in beat_positions:

    for i, detected_peak in enumerate(peaks):

        if i not in matched_detected:

            if abs(expert_peak - detected_peak) <= tolerance:

                matched += 1
                matched_detected.append(i)
                break

TP = matched
FN = len(beat_positions) - TP
FP = len(peaks) - TP

sensitivity = (TP / (TP + FN)) * 100
ppv = (TP / (TP + FP)) * 100

print("True Positives:", TP)
print("False Negatives:", FN)
print("False Positives:", FP)

print("Sensitivity:", sensitivity, "%")
print("PPV:", ppv, "%")

# Find unmatched detected peaks
false_positive_indices = []

for i in range(len(peaks)):
    if i not in matched_detected:
        false_positive_indices.append(i)

print("False positive positions:", peaks[false_positive_indices])
print("False positive times:", time[peaks[false_positive_indices]])

# Plot ECG
plt.figure(figsize=(12, 5))

plt.plot(time, filtered_ecg, label="Filtered ECG")
plt.plot(time[peaks], filtered_ecg[peaks], "ro", label="Detected R peaks")

plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude (mV)")
plt.title("R Peak Detection - Real ECG")
plt.legend()
plt.grid(True)
plt.savefig("real_ecg_record101.png", dpi=300, bbox_inches="tight")
plt.show()