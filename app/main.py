from logger import setup_logger

def main():
    logger = setup_logger()
    setup_logger()
    logger.info("Application started")

    print("Secure Task Manager CLI is running...")

if __name__ == "__main__":
    main()
