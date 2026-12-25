# ECG Signal Processing and R-Peak Detection

A beginner-friendly biomedical signal processing project using Python to analyse real ECG recordings, filter noise, detect R-peaks, and evaluate detection performance against expert annotations.

## Project Overview

Electrocardiography (ECG) records the electrical activity of the heart. This project explores basic ECG signal processing techniques using real recordings from the MIT-BIH Arrhythmia Database.

The main objective is to identify R-peaks in ECG signals and compare the detected peaks with expert-annotated heartbeat locations.

## Features

- ECG signal loading and visualisation.
- Butterworth bandpass filtering to reduce noise.
- R-peak detection using SciPy.
- Heartbeat annotation retrieval.
- Performance evaluation using Sensitivity and Positive Predictive Value (PPV).
- Visualisation of detected R-peaks.

## Technologies Used

- Python
- NumPy
- SciPy
- Matplotlib
- WFDB

## Dataset

**MIT-BIH Arrhythmia Database**

Source: https://physionet.org/content/mitdb/

Two ECG recordings were analysed:
- Record 100
- Record 101

Each analysis used a 60-second segment sampled at 360 Hz.

## Processing Methodology

1. Load real ECG recordings using WFDB.
2. Extract the first ECG signal channel.
3. Apply a fourth-order Butterworth bandpass filter (0.5–40 Hz).
4. Detect R-peaks using SciPy's `find_peaks()`.
5. Retrieve expert heartbeat annotations.
6. Match detected peaks with expert annotations using a 100 ms tolerance.
7. Calculate Sensitivity and Positive Predictive Value.

## Results

| Metric | Record 100 | Record 101 |
|---|---:|---:|
| Expert heartbeats | 74 | 71 |
| Detected R-peaks | 74 | 71 |
| True Positives | 74 | 71 |
| False Positives | 0 | 0 |
| False Negatives | 0 | 0 |
| Sensitivity | 100% | 100% |
| PPV | 100% | 100% |

*These results apply only to the selected 60-second segments and the implemented detection settings.*

## ECG Visualisations

### Record 100
![Record 100 ECG](real_ecg_record100.png)

### Record 101
![Record 101 ECG](real_ecg_record101.png)

## Performance Metrics

**Sensitivity**

Measures the proportion of expert-annotated heartbeats successfully detected.

Sensitivity = TP / (TP + FN) × 100

**Positive Predictive Value (PPV)**

Measures the proportion of detected peaks that correctly match expert annotations.

PPV = TP / (TP + FP) × 100

Where:
- TP = True Positives
- FN = False Negatives
- FP = False Positives

## How to Run

Install the required libraries:
pip install numpy scipy matplotlib wfdb

Run the real ECG analysis:
python real_ecg.py

## Limitations

- Evaluation is limited to two 60-second ECG segments.
- Detection thresholds were selected for these recordings and may not generalise to other ECG signals.
- The results do not establish clinical accuracy.
- This project is intended for educational and experimental purposes, not medical diagnosis.

## Learning Outcomes

- Understanding ECG waveforms and sampling frequency.
- Working with real biomedical signal datasets.
- Applying digital filtering techniques.
- Implementing R-peak detection.
- Evaluating signal processing performance using expert annotations.

## Author

Biomedical Engineering Student | Electronics and Communication Engineering
