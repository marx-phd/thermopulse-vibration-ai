# src/01b_plot_validation.py
"""
Diagnostic Step 1b: Time-Domain Waveform Visualizer.

Goal:
- Load the generated time-series CSV data from the data folder.
- Slice a microsecond viewport window (0.0 to 0.2 seconds) for clear cycle resolution.
- Render an interactive web-browser line plot using Plotly.

Why this script is important:
In physics, visual validation is crucial. Plotting the raw signal allows us to 
instantly verify that our underlying wave mechanics—the 60 Hz motor rotation, 
the 120 Hz bearing friction defect, and the Gaussian noise—have compounded 
into a authentic physical waveform before we pass it to our FFT analyzer.
"""

from pathlib import Path
import pandas as pd
import plotly.graph_objects as go

# -----------------------------
# Project File Target Paths
# -----------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[1]
INPUT_CSV_PATH = PROJECT_ROOT / "data" / "vibration_sensor_stream.csv"


def plot_time_domain_signal():
    """
    Reads the synthesized data and displays a sub-section window plot.
    """
    print(f"[Visualizer] Loading wave data from: {INPUT_CSV_PATH}")
    if not INPUT_CSV_PATH.exists():
        raise FileNotFoundError(f"Missing source file at {INPUT_CSV_PATH}. Run step 1 first.")
        
    # Read the data back from your disk
    df = pd.read_csv(INPUT_CSV_PATH)
    
    # Slice a 0.2-second window so the sine waves don't look like a solid black block
    sample_window = df[df["time_seconds"] <= 0.2]
    
    print("[Visualizer] Initializing interactive plotting canvas...")
    
    # Create the Plotly figure object
    fig = go.Figure()
    
    # Add the vibration wave line
    fig.add_trace(go.Scatter(
        x=sample_window["time_seconds"],
        y=sample_window["vibration_amplitude_g"],
        mode='lines',
        name='Raw Sensor Signal (g)',
        line=dict(color='#1f77b4', width=2)
    ))
    
    # Configure graph layout typography and axis lines
    fig.update_layout(
        title="🤖 ThermoPulse AI: Raw Sensor Vibration Signal (Time-Domain Preview)",
        xaxis_title="Time (Seconds)",
        yaxis_title="Acceleration Amplitude (g)",
        template="plotly_dark",  # Sleek dark mode for engineer-friendly presentation
        hovermode="x unified"
    )
    
    # Open the interactive plot inside your Mac's default web browser
    fig.show()
    print("[Visualizer] Plot opened successfully in your web browser.")


if __name__ == "__main__":
    plot_time_domain_signal()
