import logging

def setup_logger(name, level=logging.DEBUG, log_file=r"D:\Ashish Doc\Ashish\AI-engineer\Project 2 Expense Tracking System - Python\log\db_helper.log"):
    # Create a custom logger

    logger = logging.getLogger(name)

    # Configure the custom logger

    logger.setLevel(level)
    file_handler = logging.FileHandler(log_file)
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger