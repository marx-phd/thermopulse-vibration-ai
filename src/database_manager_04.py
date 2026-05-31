# src/04_database_manager.py
"""
Step 5: Local Relational Database Storage Engine (SQLite).

Goal:
- Initialize a local, self-contained SQL database file (thermopulse.db).
- Create a master table to store global machine diagnostic summaries.
- Create a child table to store individual component risk breakdowns.
- Map the parent/child tables together using an explicit Foreign Key relationship.
- Write transaction handlers to commit Pydantic objects securely to disk.

Why this step is important:
For engineering telemetry pipelines, data cannot simply drift away in terminal outputs. 
Saving these structured evaluations into an indexed SQLite database allows us to 
perform time-series trends analysis, query historically decaying components, and 
feed data instantly to our upcoming web interface.
"""

from pathlib import Path
import sqlite3

# -----------------------------
# Project File Target Paths
# -----------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_ROOT / "data" / "thermopulse.db"


# -----------------------------
# Database Setup & Initialization
# -----------------------------

def init_vibration_db() -> None:
    """
    Initializes the local SQLite database file and creates structural tables if missing.
    """
    # Auto-create the data directory path if missing
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # 1. Parent Table: Master Diagnostic Summary Logs
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS diagnostic_runs (
            run_id INTEGER PRIMARY KEY AUTOINCREMENT,
            fault_detected BOOLEAN NOT NULL,
            engineering_summary TEXT NOT NULL,
            recommended_action TEXT NOT NULL,
            recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # 2. Child Table: Granular Component Risk Breakdown Matrix
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS component_risks (
            risk_id INTEGER PRIMARY KEY AUTOINCREMENT,
            run_id INTEGER NOT NULL,
            component_name TEXT NOT NULL,
            failure_mechanism TEXT NOT NULL,
            severity_score REAL NOT NULL,
            FOREIGN KEY (run_id) REFERENCES diagnostic_runs (run_id) ON DELETE CASCADE
        )
    """)
    
    conn.commit()
    conn.close()
    print(f"[Database] Relational storage initialized and verified at: {DB_PATH.name}")


# -----------------------------
# Data Insertion Transaction Logic
# -----------------------------

def save_diagnostic_report(verified_payload) -> bool:
    """
    Takes a validated Pydantic VibrationDiagnosticPayload instance and commits 
    it across tables inside a single relational SQL transaction block.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        # 1. Insert global summary into Parent Table
        cursor.execute("""
            INSERT INTO diagnostic_runs (fault_detected, engineering_summary, recommended_action)
            VALUES (?, ?, ?)
        """, (
            int(verified_payload.primary_fault_detected),
            verified_payload.engineering_summary.strip(),
            verified_payload.recommended_action.strip()
        ))
        
        # Capture the automatically generated primary key row ID of this specific insert
        assigned_run_id = cursor.lastrowid
        
        # 2. Insert itemized component failures into Child Table
        for risk in verified_payload.detected_risks:
            cursor.execute("""
                INSERT INTO component_risks (run_id, component_name, failure_mechanism, severity_score)
                VALUES (?, ?, ?, ?)
            """, (
                assigned_run_id,
                risk.component_name.strip(),
                risk.failure_mechanism.strip(),
                risk.severity_score
            ))
            
        conn.commit()
        print(f"[Database] Success: Committed Diagnostic Run #{assigned_run_id} safely to relational tables.")
        return True
        
    except Exception as db_error:
        print(f"[Database Error] Transaction rejected! Rolling back insertion blocks. Details: {db_error}")
        conn.rollback()
        return False
    finally:
        conn.close()


# -----------------------------
# Diagnostic Verification Summary
# -----------------------------

def print_storage_summary() -> None:
    """
    Helper function to query data structures on command to verify integrity.
    """
    if not DB_PATH.exists():
        print("[Database] No active database found to query metrics from.")
        return
        
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM diagnostic_runs")
    total_runs = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM component_risks")
    total_risks = cursor.fetchone()[0]
    
    print("\n" + "-"*35 + "\n📂 LOCAL DATABASE FILE STORAGE REPORT\n" + "-"*35)
    print(f"Total Master Diagnostic Logs: {total_runs}")
    print(f"Total Itemized Component Risks: {total_risks}")
    print("-"*35)
    
    conn.close()


if __name__ == "__main__":
    # If run independently, initialize the file and display its summary
    init_vibration_db()
    print_storage_summary()
