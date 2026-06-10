# Defining the state and what are the components to fill for the langgraph

import logging
from typing import TypedDict, Optional

# Logger setup
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
formatter = logging.Formatter(
    "%(asctime)s || %(filename)s || %(levelname)s || %(message)s"
)
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)

logger.debug("State module initialized")

class BlogState(TypedDict):
    url: str
    transcript: Optional[str]
    summary: Optional[str]
    title: Optional[str]
    blog: Optional[str]
    feedback: Optional[str]
    error: Optional[str]



