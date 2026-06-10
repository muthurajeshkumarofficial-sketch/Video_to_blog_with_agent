
import logging
from langchain_google_genai import ChatGoogleGenerativeAI

from src.config.env_config import validate, logger

# Logger setup for this module
module_logger = logging.getLogger(__name__)
module_logger.setLevel(logging.DEBUG)
formatter = logging.Formatter(
    "%(asctime)s || %(filename)s || %(levelname)s || %(message)s"
)
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)
module_logger.addHandler(console_handler)
module_logger.debug("LLM creation module initialized")


# Initializing the LLM for accessibility
module_logger.info("Starting LLM initialization process")
gemini_key, model_name = validate()


class LLM:

    def __init__(self, api_key, model_name):
        module_logger.debug(f"Initializing LLM with model: {model_name}")
        self.api_key = api_key
        self.model = model_name
        module_logger.info("Creating ChatGoogleGenerativeAI instance")
        try:
            self.llm = ChatGoogleGenerativeAI(
                model=self.model,
                api_key=self.api_key,
                temperature=0
            )
            module_logger.info("LLM instance created successfully")
        except Exception as e:
            module_logger.error(f"Failed to create LLM instance: {str(e)}")
            raise


module_logger.info("Creating LLM instance")
creating_llm = LLM(gemini_key, model_name)

module_logger.info("LLM is initialized and ready to use")
llm = creating_llm.llm
module_logger.debug("LLM object assigned and ready for inference")





