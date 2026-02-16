import logging
import os

LOG_DIR="logs"
LOG_FILE="secure_task_manager.log"

def setup_logger():
    """
    Configure application logging.
    Creates logs directory if it does not exist.
    Returns configured logger instance.
    """

    # Create logs directory if missing
    if not os.path.exists(LOG_DIR):
        os.makedirs(LOG_DIR)

    logger = logging.getLogger("secure_task_manager")
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        file_handler = logging.FileHandler(os.path.join(LOG_DIR,LOG_FILE))
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
        )

        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger
