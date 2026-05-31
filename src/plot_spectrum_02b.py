# src/02b_plot_spectrum.py
"""
Diagnostic Step 2b: Frequency Spectrum Visualizer (FFT Verification).

Goal:
- Load the raw time-series vibration CSV.
- Compute the FFT live to plot the entire continuous frequency spectrum line.
- Render an interactive graph using Plotly to visually verify peak isolation.

Why this script is important:
In wave physics and acoustics, this plot is called a power spectrum or 
vibration signature. Plotting it allows us to visually prove that the FFT 
successfully squashed the background noise down, causing the hidden 60 Hz 
and 120 Hz mechanical spikes to stand out with unmistakable clarity.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import plotly.graph_objects as go

# -----------------------------
# Project File Target Paths
# -----------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent
INPUT_CSV_PATH = PROJECT_ROOT / "data" / "vibration_sensor_stream.csv"


def plot_frequency_spectrum():
    """
    Computes the frequency array and opens an interactive spectrum line plot.
    """
    print(f"[Visualizer] Processing signal for plot from: {INPUT_CSV_PATH}")
    if not INPUT_CSV_PATH.exists():
        raise FileNotFoundError(f"Missing source data at {INPUT_CSV_PATH}. Run step 1 first.")
        
    # 1. Load the data
    df = pd.read_csv(INPUT_CSV_PATH)
    amplitude = df["vibration_amplitude_g"].to_numpy()
    total_samples = len(df)
    sampling_rate = 1000 # 1 kHz sample rate
    
    # 2. Compute the FFT line array
    fft_output = np.fft.fft(amplitude)
    fft_magnitudes = np.abs(fft_output) / total_samples
    frequencies = np.fft.fftfreq(total_samples, d=1.0/sampling_rate)
    
    # Filter for positive frequencies and scale magnitudes by 2
    positive_mask = (frequencies >= 0) & (frequencies <= 250) # Limit x-axis view to 250 Hz
    plot_freqs = frequencies[positive_mask]
    plot_mags = fft_magnitudes[positive_mask]
    plot_mags[1:] = plot_mags[1:] * 2
    
    print("[Visualizer] Launching interactive spectrum canvas...")
    
    # 3. Render Plotly Figure
    fig = go.Figure()
    
    # Draw the baseline continuous spectrum
    fig.add_trace(go.Scatter(
        x=plot_freqs,
        y=plot_mags,
        mode='lines',
        name='Vibration Spectrum',
        line=dict(color='#00cc96', width=1.5)
    ))
    
    # Update layout presentation styles
    fig.update_layout(
        title="🤖 ThermoPulse AI: Vibration Frequency Spectrum (FFT Domain)",
        xaxis_title="Frequency (Hertz / Hz)",
        yaxis_title="Energy Magnitude (Acceleration Amplitude in g)",
        template="plotly_dark",
        hovermode="x unified"
    )
    
    fig.show()
    print("[Visualizer] Frequency spectrum plot opened in your web browser.")


if __name__ == "__main__":
    plot_frequency_spectrum()
