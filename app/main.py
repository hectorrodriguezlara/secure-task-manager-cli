from logger import setup_logger
from exceptions import TaskNotFoundError, SecureTaskManagerError


def main():
    logger = setup_logger()
    try:
        logger.info("Application started")
        logger.warning("This is a warning example")

        print("Secure Task Manager CLI is running...")

        # Simulate error
        raise TaskNotFoundError("Task ID 1 does not exist.")
    except SecureTaskManagerError as e:
        logger.exception(f"Application error: {e}")
        print(f"Error: {e}")

    except Exception as e:
        logger.exception(f"Unexpected critical error: {e}")
        print("A critical unexpected error occurred.")

    print("Secure Task Manager CLI is running...")


if __name__ == "__main__":
    main()
