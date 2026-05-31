# src/05_run_automation_pipeline.py
"""
Step 6: Master End-to-End Diagnostic Automation Pipeline.

Goal:
- Dynamically link all physics processing, AI reasoning, and SQL database layers.
- Load the raw time-series vibration matrix data automatically.
- Pass the values through the Step 2 Fast Fourier Transform math engine.
- Route the extracted frequency JSON peaks through our Step 4 local AI Agent.
- Enforce strict Pydantic contract validation firewalls over the text output.
- Ingest approved mechanical diagnostic summaries directly into SQLite tables.

Why this step is important:
This script acts as the master orchestrator. Instead of running scripts manually, 
this mimics a real-world edge industrial automation system where sensor logs are 
ingested, mathematically analyzed, interpreted by a local AI agent, and stored 
relationally with zero human latency.
"""

import json
from pathlib import Path
import sys

# Force the project root directory into Python's search path pool
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
# ------------------------------------------------==========
# 1. Unified Programmatic File Sub-Module Loading Mechanics
# ------------------------------------------------==========

# Load the Step 2 FFT Signal Processor function
import src.signal_processor_02 as signal_processor

# Load the Step 3/4 AI Agent query definitions and Pydantic validator classes
import src.ai_diagnostic_agent_03 as ai_agent
from src.ai_diagnostic_agent_03 import VibrationDiagnosticPayload

# Load the Step 5 Database Manager initialization and insertion functions
import src.database_manager_04 as database_manager

# ------------------------------------------------==========
# 2. Main Executive Automation Pipeline Loop
# ------------------------------------------------==========
import src.generate_wave_data_01 as wave_generator
def execute_complete_diagnostic_system():
    """
    Orchestrates the entire data transformation pipeline lifecycle end-to-end.
    """
    print("="*65)
    print("⚡ THERMOPULSE AI: EXECUTING CONTINUOUS MONITORING PIPELINE ⚡")
    print("="*65)
        # This forces the physics engine to regenerate a brand new randomized wave file on every click!
    wave_generator.main() 
    # Step A: Initialize local database file schema boundaries if missing
    database_manager.init_vibration_db()
    
    # Step B: Trigger Fast Fourier Transform (FFT) Math Engine over raw wave data
    print("\n--- PHASE 1: MATHEMATICAL SIGNAL DECONSTRUCTION ---")
    try:
        fft_result_dict = signal_processor.process_vibration_signal()
        # Convert our dictionary payload to string format for text-based transport
        peaks_payload_string = json.dumps(fft_result_dict)
    except Exception as err:
        print(f"❌ Math Engine Error: Pipeline execution aborted. Details: {err}")
        return

    # Step C: Dispatch isolated frequency peaks to our local in-memory AI Agent
    print("\n--- PHASE 2: LOCAL AI LOGICAL RAISONING & DIAGNOSTICS ---")
    try:
        raw_agent_response = ai_agent.query_local_agent(peaks_payload_string)
        agent_dict = json.loads(raw_agent_response)
    except Exception as err:
        print(f"❌ AI Transport Error: Pipeline execution aborted. Details: {err}")
        return

    # Step D: Route the AI text output dictionary through Pydantic security gates
    print("\n--- PHASE 3: DETERMINISTIC STRUCTURAL VALIDATION ---")
    try:
        validated_object = VibrationDiagnosticPayload(**agent_dict)
        print(" ✅ Safety Firewall Clear: AI payload complies with system contracts.")
    except Exception as validation_err:
        print(f"❌ Security Firewall Block: AI returned corrupt or invalid telemetry schema parameters.")
        print(f"Details: {validation_err}")
        return

    # Step E: Commit verified diagnostic summaries safely across SQLite tables
    print("\n--- PHASE 4: TRANSACTIONAL RELATIONAL STORAGE ---")
    db_success = database_manager.save_extracted_receipt(validated_object) if hasattr(database_manager, 'save_extracted_receipt') else database_manager.save_diagnostic_report(validated_object)
    
    if db_success:
        print("\n" + "="*65)
        print("🎉 SUCCESS: MECHANICAL HEALTH INTAKE TRANSACTION COMPLETE 🎉")
        print("="*65)
        # Query database directly to verify our rows exist
        database_manager.print_storage_summary()
    else:
        print("❌ Storage Error: Transaction rolled back at database ingestion layer.")


if __name__ == "__main__":
    execute_complete_diagnostic_system()
