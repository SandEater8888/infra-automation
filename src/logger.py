import logging
import os

# Create logs directory if it doesn't exist
log_dir = "logs"
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

log_file = os.path.join(log_dir, "provisioning.log")

# Configure logger
logger = logging.getLogger("Provisioner")
logger.setLevel(logging.INFO)

# Create formatters
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

# File Handler (Writes to the log file)
file_handler = logging.FileHandler(log_file)
file_handler.setFormatter(formatter)

# Console Handler (Prints to screen)
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)

# Add handlers to logger
if not logger.handlers:
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)