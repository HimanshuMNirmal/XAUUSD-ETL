from app.database.db_connection import engine
from app.logging.logging import log_error, log_info

try:
    engine.connect()
    log_info("Connection successful")
except Exception as e:
    log_error(f"Connection failed {e}")