A web-based application for the early, low-cost screening of Parkinson's Disease using voice analysis. Users can upload or record audio directly via smartphone or PC. A Flask backend extracts key acoustic features (Jitter, Shimmer, ZCR, MFCCs) and applies trained models (Random Forest, SVM) to detect early PD indicators.

🎯 Problem Statement

Parkinson's disease is a progressive neurological disorder causing unintended movements like shaking, stiffness, and balance issues. Early detection is critical for effective medication and management, but conventional diagnosis can be costly and inaccessible. This project provides a low-cost, smartphone-accessible screening tool that detects early voice changes associated with the disease.

🌟 App Features

Cross-Platform Access: Accessible on both PC and mobile devices.

Direct Audio Input: Features a built-in voice recorder and supports .m4a file uploads for native compatibility.

Audio Trimming: Allows users to manually specify start and end times to analyze specific audio sections.

Instant Results: Seamlessly processes the audio through a Flask backend and displays the diagnosis ("Healthy" or "Parkinson") on the screen.

🛠️ Methodology

1. Data Preprocessing

Noise Reduction & Trimming: Utilizes librosa to remove unwanted noise, low-amplitude fluctuations, and silent sections.

Framing: Splits the audio into short frames with a 50% overlap.

Voiced vs. Unvoiced Detection: Evaluates short-time average Zero Crossing Rate (ZCR) and energy to separate the signal. Frames with low ZCR and high energy are classified as "Voiced."

2. Feature Extraction

Extracts acoustic features that are highly sensitive to vocal cord impairments:

Shimmer: Amplitude variability across consecutive cycles (extracted from the voiced part).

Jitter: Frequency (pitch) variability across cycles (extracted from the voiced part).

MFCCs: Mel-Frequency Cepstral Coefficients to map the short-term power spectrum.

ZCR: Zero Crossing Rate calculated from the full speech signal.

3. Feature Selection

To optimize the machine learning models, redundant data was removed using two approaches:

Filter Approach (Statistical): Used Mutual Information to remove highly correlated features.

Wrapper Approach (Sequential Forward Selection): Used a Random Forest Regressor to sequentially add the most impactful features for detection.

4. Classification Models

Trained on an 80-20 train-test split using:

Random Forest

Support Vector Machine (SVM)

Logistic Regression

📊 Results & Performance

The system was validated on multiple datasets to ensure reliability:

Primary Dataset Validation: Achieved 77.2% Accuracy, 85.71% Precision, and 60% Recall on untrained data.

External Dataset Validation: Achieved 70.0% Accuracy, 72.72% Precision, and 57.14% Recall when tested against an entirely independent source (UCI Parkinson Speech Dataset).

💻 Tech Stack

Frontend: HTML, CSS, JavaScript

Backend: Python, Flask

Audio Processing: Librosa (Python) / previously prototyped in MATLAB

Hosting: Replit
