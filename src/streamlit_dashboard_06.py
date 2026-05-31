# src/streamlit_dashboard_06.py
"""
Step 7: Interactive Mechanical Diagnostics Dashboard.

Goal:
- Provide a clean browser interface connected to the thermopulse.db file.
- Visualize overall facility machine health metrics and total diagnostic counts.
- Plot interactive Time-Domain waves and Frequency-Domain spectrum charts.
- List historical diagnostics and detailed component risk maps side-by-side.
- Provide a direct UI button to trigger the master pipeline automation live.

Why this step is important:
Raw database rows and code terminals are hard for operators to interpret. 
This dashboard bridges complex wave mathematics and AI reasoning into an 
intuitive frontend, mimicking an industrial control room monitoring terminal.
"""

import sys
import sqlite3
from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
import numpy as np

# Force the project root directory into Python's search path pool
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Dynamic loading handles for your sub-modules
import src.run_automation_pipeline_05 as pipeline_automation

# -----------------------------
# Configuration & Layout Settings
# -----------------------------
st.set_page_config(
    page_title="ThermoPulse AI Dashboard",
    page_icon="⚡",
    layout="wide"
)

DB_PATH = PROJECT_ROOT / "data" / "thermopulse.db"
WAVE_CSV_PATH = PROJECT_ROOT / "data" / "vibration_sensor_stream.csv"

# -----------------------------
# Database Connection Helpers
# -----------------------------
def get_db_connection():
    return sqlite3.connect(DB_PATH)

def load_ui_metrics():
    """Calculates summary KPIs from SQLite data."""
    conn = get_db_connection()
    runs_df = pd.read_sql_query("SELECT * FROM diagnostic_runs ORDER BY run_id DESC", conn)
    risks_df = pd.read_sql_query("SELECT * FROM component_risks", conn)
    conn.close()
    return runs_df, risks_df

# -----------------------------
# Main Application UI Structure
# -----------------------------
st.title("⚡ ThermoPulse AI: Thermal & Vibration Intelligence")
st.markdown("Running **Qwen 2.5 (3B)** 100% locally on your Mac. Offline mechanical edge diagnostics.")
st.write("---")

# Safety Check: Verify database exists
if not DB_PATH.exists():
    st.error("⚠️ Database missing. Run the pipeline script first to generate metrics.")
else:
    runs, risks = load_ui_metrics()

    # -----------------------------
    # Row 1: Key Performance Metrics (KPIs)
    # -----------------------------
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label="Total Continuous Scans Run", value=len(runs))
    with col2:
        critical_faults = runs[runs["fault_detected"] == 1].shape[0] if len(runs) > 0 else 0
        st.metric(label="Active Critical Anomalies", value=critical_faults, delta=int(critical_faults), delta_color="inverse")
    with col3:
        avg_severity = risks["severity_score"].mean() * 100 if len(risks) > 0 else 0.0
        st.metric(label="Average Component Risk Severity", value=f"{avg_severity:.1f}%")

    st.write("---")

    # -----------------------------
    # Row 2: Live Signal Chart Visualizations
    # -----------------------------
    st.subheader("🔬 Signal Visualizer (Time vs. Frequency Domain)")
    
    if WAVE_CSV_PATH.exists():
        chart_col1, chart_col2 = st.columns(2)
        
        # Load raw sensor data for plotting
        wave_df = pd.read_csv(WAVE_CSV_PATH)
        
        with chart_col1:
            st.markdown("**Time-Domain Waveform** (Superposition of all mixed components)")
            # Slice first 0.15 seconds to make the wave crisp
            window_df = wave_df[wave_df["time_seconds"] <= 0.15]
            
            fig_time = go.Figure()
            fig_time.add_trace(go.Scatter(x=window_df["time_seconds"], y=window_df["vibration_amplitude_g"], name="Signal (g)", line=dict(color="#1f77b4")))
            fig_time.update_layout(template="plotly_dark", xaxis_title="Time (Sec)", yaxis_title="Amplitude (g)", height=320, margin=dict(l=20, r=20, t=20, b=20))
            st.plotly_chart(fig_time, use_container_width=True)
            
        with chart_col2:
            st.markdown("**Frequency-Domain Spectrum** (FFT Prism isolating underlying spikes)")
            # Compute FFT line for graph view
            amp = wave_df["vibration_amplitude_g"].to_numpy()
            n = len(amp)
            fft_mags = np.abs(np.fft.fft(amp)) / n
            freqs = np.fft.fftfreq(n, d=1.0/1000)
            
            mask = (freqs >= 0) & (freqs <= 200)
            plot_freqs, plot_mags = freqs[mask], fft_mags[mask]
            plot_mags[1:] = plot_mags[1:] * 2
            
            fig_freq = go.Figure()
            fig_freq.add_trace(go.Scatter(x=plot_freqs, y=plot_mags, name="Spectrum Energy", line=dict(color="#00cc96")))
            fig_freq.update_layout(template="plotly_dark", xaxis_title="Frequency (Hz)", yaxis_title="Energy Magnitude (g)", height=320, margin=dict(l=20, r=20, t=20, b=20))
            st.plotly_chart(fig_freq, use_container_width=True)
    else:
        st.info("Waveform logging file missing. Cannot render live analytics charts.")

    st.write("---")

    # -----------------------------
    # Row 3: Relational Records Explorer
    # -----------------------------
    st.subheader("📋 Historical Relational Records Explorer")
    if runs.empty:
        st.info("No historical logs inside the database.")
    else:
        left_col, right_col = st.columns([3, 2])
        with left_col:
            st.markdown("**Master Diagnostic Log Runs**")
            selected_run_id = st.selectbox(
                "Select a monitoring run timestamp to audit:",
                options=runs["run_id"].tolist(),
                format_func=lambda x: f"Run #{x} | Timestamp: {runs[runs['run_id'] == x]['recorded_at'].values[0]}"
            )
            st.dataframe(runs, use_container_width=True, hide_index=True)
            
        with right_col:
            st.markdown(f"**Itemized Component Risks for Run #{selected_run_id}**")
            conn = get_db_connection()
            current_risks = pd.read_sql_query("SELECT component_name, failure_mechanism, severity_score FROM component_risks WHERE run_id = ?", conn, params=(int(selected_run_id),))
            conn.close()
            
            if current_risks.empty:
                st.success("✅ This continuous monitoring cycle cleared with zero component structural risks found.")
            else:
                st.dataframe(current_risks.rename(columns={"component_name": "Component", "failure_mechanism": "Defect Type", "severity_score": "Severity"}), use_container_width=True, hide_index=True)
                
                # Fetch text descriptions out of selected log run row
                selected_run_data = runs[runs["run_id"] == selected_run_id]
                st.warning(f"📝 **AI Diagnostic Summary:**\n{selected_run_data['engineering_summary'].values[0]}")
                st.info(f"🔧 **Recommended Engineering Actions:**\n{selected_run_data['recommended_action'].values[0]}")

    # -----------------------------
    # Row 4: Live Automated Monitoring Controller
    # -----------------------------
    st.write("---")
    st.subheader("🚀 Live Telemetry Automation Operations")
    if st.button("⚡ Run Live System Scan Iteration"):
        with st.spinner("Executing end-to-end monitoring sweep..."):
            pipeline_automation.execute_complete_diagnostic_system()
            st.success("Scan completed, audited by AI Agent, and logged into SQLite!")
            st.rerun()
