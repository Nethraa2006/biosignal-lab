import numpy as np
from scipy.signal import find_peaks
ecg=np.array([0,1,3,1,0,1,5,1,0,1,4,0])
peaks,properties  = find_peaks(ecg,height=2)
print("R peak positions:",peaks)
print("R peak values:",ecg[peaks])
sampling_frequency =10
rr_intervals=np.diff(peaks)/sampling_frequency
print("RR intervals:",rr_intervals)
heart_rate = 60 / np.mean(rr_intervals)
print("Average Heart Rate:", heart_rate, "BPM")
