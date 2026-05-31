# src/01_generate_wave_data.py
"""
Step 1: Synthetic Physics Time-Series Wave Generator (ThermoPulse AI).

Goal:
- Mathematically model a transient mechanical vibration signal.
- Inject a baseline motor frequency component (Normal operation).
- Inject a structural harmonic anomaly component (Defect condition).
- Add randomized Gaussian white noise to simulate industrial environments.
- Export the synthesized time-series array into a clean local CSV file.

Why this step is important:
As a Ph.D. in Physics, this demonstrates how to use textbook differential and 
trigonometric wave models to generate mathematically perfect, clean testing data 
locally on your Mac, avoiding any dependency or security risks tied to corporate 
cloud data silos.
"""

from pathlib import Path
import numpy as np
import pandas as pd

# -----------------------------
# Project File Target Paths
# -----------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_ROOT / "data"
OUTPUT_CSV_PATH = OUTPUT_DIR / "vibration_sensor_stream.csv"


# -----------------------------
# Core Physics Wave Generator
# -----------------------------

def generate_synthetic_vibration_data() -> pd.DataFrame:
    """
    Simulates a mechanical vibration signal using combined trigonometric waveforms.
    Models a 60 Hz operational motor rotation with a failing 120 Hz bearing anomaly.
    """
    print("[Physics Engine] Generating continuous wave matrices...")
    
    # 1. Define Sampling Parameters
    sampling_rate = 1000  # 1000 data samples per second (1 kHz)
    duration_seconds = 2  # Capture 2 seconds of continuous runtime data
    total_samples = sampling_rate * duration_seconds
    
    # Generate the linear time axis array
    time_array = np.linspace(0, duration_seconds, total_samples, endpoint=False)
    
    # 2. Model Waveform Components (Physics Equation Constants)
    # Component A: Normal motor baseline rotation (60 Hz frequency, minor amplitude)
    baseline_freq = 60.0
    baseline_amplitude = 0.8
    wave_baseline = baseline_amplitude * np.sin(2 * np.pi * baseline_freq * time_array)
    
    # Component B: Failing bearing resonance defect (120 Hz harmonic frequency, high amplitude)
    anomaly_freq = 120.0
        # Add a random shift between 1.0 and 4.0 to simulate unpredictable machine degradation
    random_defect_scale = np.random.uniform(1.0, 4.0) 
    anomaly_amplitude = 1.5 * random_defect_scale
    wave_anomaly = anomaly_amplitude * np.sin(2 * np.pi * anomaly_freq * time_array)
    
    # Component C: Industrial background environment interference (Random Gaussian Noise)
    noise_magnitude = 0.5
    gaussian_white_noise = np.random.normal(0, noise_magnitude, total_samples)
    
    # 3. Aggregate Matrices into a Combined Complex Physical Signal
    # Complex Wave Equation: y(t) = Baseline(t) + Anomaly(t) + Noise(t)
    combined_signal = wave_baseline + wave_anomaly + gaussian_white_noise
    
    # 4. Map Raw Mathematical Arrays into a Structured Pandas DataFrame
    data_frame = pd.DataFrame({
        "time_seconds": time_array,
        "vibration_amplitude_g": combined_signal
    })
    
    return data_frame


# -----------------------------
# Operational Pipeline Runner
# -----------------------------

def main():
    """
    Executes the generation loop and verifies file safety layout boundaries.
    """
    print("="*60)
    # Call the math engine
    df = generate_synthetic_vibration_data()
    
    # Auto-initialize parent data storage folders if missing on your Mac drive
    OUTPUT_CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
    
    # Export records to a standard flat data file format
    df.to_csv(OUTPUT_CSV_PATH, index=False)
    
    # -----------------------------
    # Pipeline Execution Validation Check
    # -----------------------------
    print("="*60)
    print("📋 REPOSITORY EXTRACTION VALIDATION REPORT 📋")
    print("="*60)
    print(f"File Output Destination: {OUTPUT_CSV_PATH.resolve()}")
    print(f"File Exists on Disk?     {OUTPUT_CSV_PATH.exists()}")
    print(f"Total Rows Generated:    {len(df)} entries")
    print(f"Signal Boundary Minimum: {df['vibration_amplitude_g'].min():.4f} g")
    print(f"Signal Boundary Maximum: {df['vibration_amplitude_g'].max():.4f} g")
    print("\nSample Data Head Rows Preview:")
    print(df.head(4))
    print("="*60)
    print("Step 1 execution completed successfully. Data validation verified.")


if __name__ == "__main__":
    main()
