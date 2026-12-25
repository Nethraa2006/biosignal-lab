import numpy as np
import matplotlib.pyplot as plt

# Create sample signal
time = np.linspace(0, 5, 500)

signal = np.sin(2 * np.pi * 2 * time)

# Add some noise
noise = 0.3 * np.random.randn(500)

noisy_signal = signal + noise

# Apply moving average filter
filtered_signal = np.convolve(
    noisy_signal,
    np.ones(5)/5,
    mode="same"
)

# Plot signals
plt.figure(figsize=(12, 5))

plt.plot(time, noisy_signal, label="Noisy Signal")
plt.plot(time, filtered_signal, label="Filtered Signal")

plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.title("ECG Signal Filtering - Demonstration")
plt.legend()
plt.grid(True)
plt.show()