# src/02_signal_processor.py
"""
Step 2: Signal Processing Layer - Fast Fourier Transform (FFT).

Goal:
- Load the raw time-series vibration CSV generated in Step 1.
- Apply a Fast Fourier Transform (FFT) to convert data from Time to Frequency domain.
- Calculate the frequency array and corresponding magnitude spectrum.
- Filter out negative frequencies (symmetric artifacts of the FFT process).
- Automatically detect and isolate the highest operational frequency energy peaks.
- Export the clean frequency peaks into a text log file for local LLM usage.

Why this step is important:
In physics and mechanical acoustics, raw time-series waveforms obscure defects 
due to superposition. The FFT acts as a mathematical prism, separating the 
combined signal into distinct frequency spikes, instantly exposing hidden 
mechanical anomalies.
"""

from pathlib import Path
import numpy as np
import pandas as pd

# -----------------------------
# Project File Target Paths
# -----------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent
INPUT_CSV_PATH = PROJECT_ROOT / "data" / "vibration_sensor_stream.csv"
OUTPUT_PEAKS_PATH = PROJECT_ROOT / "data" / "extracted_frequency_peaks.json"
# -----------------------------
# Core FFT Signal Processor
# -----------------------------

def process_vibration_signal() -> dict:
    """
    Applies an FFT algorithm to isolate hidden mechanical frequency spikes.
    Identifies the primary operating frequencies and logs their energy values.
    """
    print(f"[Signal Processor] Extracting records from: {INPUT_CSV_PATH}")
    if not INPUT_CSV_PATH.exists():
        raise FileNotFoundError(f"Missing baseline telemetry file at {INPUT_CSV_PATH}. Run step 1 first.")
        
    # 1. Load the raw data arrays
    df = pd.read_csv(INPUT_CSV_PATH)
    time = df["time_seconds"].to_numpy()
    amplitude = df["vibration_amplitude_g"].to_numpy()
    
    total_samples = len(time)
    
    # Calculate the exact sampling rate dynamically based on time axis steps
    time_delta = time[1] - time[0]
    sampling_rate = int(1.0 / time_delta)
    
    # 2. Execute Fast Fourier Transform Math
    print("[Signal Processor] Executing Fast Fourier Transform matrix conversions...")
    fft_complex_output = np.fft.fft(amplitude)
    
    # Compute the absolute magnitudes, scaling by sample size to normalize amplitudes
    fft_magnitudes = np.abs(fft_complex_output) / total_samples
    
    # Generate the corresponding frequency bin axis mapping
    frequencies = np.fft.fftfreq(total_samples, d=1.0/sampling_rate)
    
    # 3. Filter for Positive Frequencies Only (Discard symmetric mirroring)
    positive_mask = frequencies >= 0
    clean_frequencies = frequencies[positive_mask]
    clean_magnitudes = fft_magnitudes[positive_mask]
    
    # Scale magnitudes by 2 to account for energy split during the complex transform
    # (Except for the 0 Hz DC offset component)
    clean_magnitudes[1:] = clean_magnitudes[1:] * 2
    
    # 4. Automate Peak Extraction Isolation
    print("[Signal Processor] Scanning frequency arrays for absolute energy spikes...")
    # Find indices where the energy magnitude exceeds an operational baseline threshold
    peak_indices = np.where(clean_magnitudes > 0.2)[0]
    
    extracted_peaks = []
    for idx in peak_indices:
        freq = float(clean_frequencies[idx])
        mag = float(clean_magnitudes[idx])
        
        # Filter out minor background noise spikes, focus on clean whole integers
        if freq > 5.0:
            extracted_peaks.append({
                "frequency_hz": round(freq, 1),
                "energy_magnitude_g": round(mag, 3)
            })
            
    # Sort peaks by energy density to prioritize dominant frequencies
    extracted_peaks.sort(key=lambda x: x["energy_magnitude_g"], reverse=True)
    
    return {"detected_peaks": extracted_peaks}


# -----------------------------
# Operational Pipeline Runner
# -----------------------------

def main():
    """
    Runs the FFT extraction cycle and saves the structured logs onto the Mac filesystem.
    """
    print("="*60)
    result_payload = process_vibration_signal()
    
    # Export the clean peaks payload as structured JSON data for upcoming LLM analysis
    with open(OUTPUT_PEAKS_PATH, "w", encoding="utf-8") as f:
        json.dump(result_payload, f, indent=2)
        
    # -----------------------------
    # Pipeline Execution Validation Check
    # -----------------------------
    print("="*60)
    print("📋 SIGNAL PROCESSING VALIDATION REPORT 📋")
    print("="*60)
    print(f"Peaks JSON Destination: {OUTPUT_PEAKS_PATH.resolve()}")
    print(f"File Successfully Saved? {OUTPUT_PEAKS_PATH.exists()}")
    print("\nExtracted Engineering Frequency Spectrum JSON Summary:")
    print(json.dumps(result_payload, indent=2))
    print("="*60)
    print("Step 2 completed successfully. The hidden signal structure is fully exposed.")


if __name__ == "__main__":
    # Handle implicit local imports to bypass standard JSON library namespaces on runtime checks
    import json
    main()
