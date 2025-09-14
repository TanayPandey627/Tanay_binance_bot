import logging

# Configure logging
logging.basicConfig(
    filename="bot.log",        # log file
    level=logging.INFO,        # log everything INFO and above
    format="%(asctime)s - %(levelname)s - %(message)s",  # timestamp + level + msg
)

def log(message, level="info"):
    """
    Logs a message to bot.log with a given level.
    :param message: Text message to log
    :param level: "info", "error", "warning"
    """
    if level == "info":
        logging.info(message)
    elif level == "error":
        logging.error(message)
    elif level == "warning":
        logging.warning(message)
    else:
        logging.debug(message)
