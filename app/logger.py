import logging
import os
from logging.handlers import RotatingFileHandler

LOG_DIR="logs"
LOG_FILE="secure_task_manager.log"

def setup_logger():

    # Create logs directory if missing
    if not os.path.exists(LOG_DIR):
        os.makedirs(LOG_DIR)

    logger = logging.getLogger("secure_task_manager")
    logger.setLevel(logging.INFO)
    logger.propagate=False
    # Prevent duplicate handler
    if logger.handlers:
        return logger

    # Common log format
    formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
        )
    # File Handler with Rotation
    file_handler = RotatingFileHandler(
        os.path.join(LOG_DIR, LOG_FILE),
        maxBytes=1024 * 1024,  # 1MB
        backupCount=3  # keep 3 old log files
    )

    file_handler.setFormatter(formatter)

    # Console Handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    return logger
