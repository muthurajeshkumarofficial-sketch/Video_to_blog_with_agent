import os
from dotenv import load_dotenv
import logging


# For loading the file in the env file



def setup_logger():

    # Setting up the logger to access the logger anywhere

    logger=logging.getLogger(__name__)

    logger.setLevel(logging.DEBUG)



    formatter=logging.Formatter(
        "%(asctime)s || %(filename)s || %(levelname)s || %(message)s"
    )

    console_handler=logging.StreamHandler()

    console_handler.setFormatter(formatter)

    logger.addHandler(console_handler)


    return logger





logger=setup_logger()



def validate():
    logger.info("Validation running for checking the availability")
    load_dotenv()
    logger.debug("Environment variables loaded from .env file")

    gemini_key = os.getenv('GEMINI_API_KEY', "")
    model_name = "gemini-2.5-flash-lite"
    logger.debug(f"Attempting to use model: {model_name}")

    if gemini_key:
        logger.info(f"Gemini key is loaded and ready to move ahead with model {model_name}")
        return gemini_key, model_name
    else:
        logger.error("GEMINI_API_KEY not found in environment variables")
        raise ValueError("GEMINI_API_KEY environment variable is not set")
    






