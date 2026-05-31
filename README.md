# ThermoPulse AI: Physics-Informed Local Time-Series & Vibration Diagnostics

An offline, physics-informed AI edge diagnostic application designed to analyze unsteady mechanical waves and transient vibrations in heavy machinery. The architecture utilizes a local 3B parameter model to automate early defect detection and structural acoustic monitoring, running 100% locally with zero internet data leakage.

## Technical System Architecture

[ Raw Sensor Telemetry ] ──► [ SciPy FFT Prism ] ──► [ Local Qwen 2.5 3B ] ──► [ Pydantic Firewall ] ──► [ SQLite Relational DB ]

## Core Features & Engineering Highlights
- **100% Local Data Privacy**: Operates completely offline via an internal loopback network, protecting highly sensitive corporate industrial telemetry data from cloud API leaks.
- **Advanced Signal Processing**: Implements a Fast Fourier Transform (FFT) using `numpy` and `scipy` to deconstruct chaotic time-series wave data (superposition) into isolated, discrete frequency spectra components.
- **Dynamic Physics Randomization**: Simulates real-world mechanical degradation trends over time by introducing stochastic harmonic amplitude variation across consecutive tracking iterations.
- **Deterministic Containment Firewall**: Configures strict Pydantic v2 schemas to parse probabilistic text outputs into type-safe data schemas, enforcing programmatic boundaries over AI analysis.
- **Relational Storage Matrix**: Indexes timestamped system runs and itemized component risk severities across an SQLite architecture using cascading foreign keys.

## Step-by-Step Local Deployment Setup

### 1. Prerequisites & Environment Initialization
Ensure you have downloaded and launched **Ollama for Mac** via [ollama.com](https://ollama.com). Pull the core JSON-optimized language model from your terminal application:
```zsh
ollama run qwen2.5:3b
```

Next, initialize your isolated developmental virtual environment bubble on your Mac:
```zsh
# Clone your repository path workspace
cd thermopulse-vibration-ai

# Initialize and launch python environment
python3 -m venv .venv
source .venv/bin/activate

# Ingest core scientific dependencies
pip install -r requirements.txt
```

### 2. Manual Pipeline Component Validation Steps
```zsh
# Step 1: Generate initial synthetic wave data arrays
python3 src/generate_wave_data_01.py

# Step 1b: Visually audit time-domain waveform canvas inside browser
python3 src/plot_validation_01b.py

# Step 2: Run FFT math matrix and extract frequency peaks
python3 src/signal_processor_02.py

# Step 2b: Visually audit frequency spectrum spikes inside browser
python3 src/plot_spectrum_02b.py

# Step 3 & 4: Run validation schemas and local AI diagnostics
python3 src/ai_diagnostic_agent_03.py
```

### 3. Launching the Industrial Monitoring UI Dashboard
To run the automated pipeline and interactive operations room terminal, execute the Streamlit launcher:
```zsh
streamlit run src/streamlit_dashboard_06.py
```

## Applied Physics System Benchmarks


| Component Attribute | Baseline Operation Specification | Harmonic Anomaly Target |
| :--- | :--- | :--- |
| **Monitored Frequency** | 60.0 Hz (1x Rotational Running Speed) | 120.0 Hz (2x Structural Resonance Defect) |
| **Vibration Wave Form** | Clean sinusoidal baseline trajectory | High-amplitude friction misalignment wave |
| **System Processing Status** | Approved (Normal Operational Parameters) | ⚠️ Flagged (Triggers Automated AI Severity Alert) |