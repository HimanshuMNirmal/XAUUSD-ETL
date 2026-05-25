import threading
import os

from app.database.create_tables import create_tables
from app.scheduler.run_pipeline import run_pipeline

def run_dashboard():
    os.system(
        "python -m streamlit run app/dashboard/dashboard.py"
    )

if __name__ == "__main__":

    create_tables()

    pipeline_thread = threading.Thread(
        target=run_pipeline
    )

    pipeline_thread.start()

    run_dashboard()