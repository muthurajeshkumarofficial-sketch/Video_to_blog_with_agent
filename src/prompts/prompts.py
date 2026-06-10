
import logging

# Logger setup
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
formatter = logging.Formatter(
    "%(asctime)s || %(filename)s || %(levelname)s || %(message)s"
)
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)

logger.debug("Prompts module initialized")

# used the summarize node , where the summary of the TRANSCRIPT is generated

def summarize_prompt(transcript: str) -> str:

    return f"""

        You are a Script writer for the Blog generation provided with the 

        Transcript : {transcript} from the youtube video that is given by the user

        Generate the summary for the blog_generation with the Important facts and Keypoints into 

        plain text with no markdown , no special symbols 


"""


# Prompt for the blog where SUMMARY NODE result is passed


def blog_generation_prompt(summary:str) -> str:
   
    return f"""Your are a Blog generator that generates the blog from the summary that is given
        summary:
        {summary}

        generate the blog that is good for the user regarding the summary that is given.Dont miss any details and make user understand

        RESPONSE STYLE:
        
        -- respond in the plain english , dont use any special symbols or any markdowns
        -- be concise and precise about the details
    
    """



# TITILE GENERATION PROMPT 


def title_generation_prompt(summary:str) -> str:
   return f"""Read the entire summary {summary}  and generate the 1 title for this in 1 line that should be appropriate and be fitting not random

    RESPONSE STYLE:
        -- respond in the plain english , dont use any special symbols or any markdowns
        -- Title should in 1 line , not more that 1
   """



def feedback_generation_prompt(title:str , summary:str) -> str:

    return f"""Generate the feedback for the summary{summary} that is given 

            explain what are the usecase in the project 

            and what are the people it is suitable 

            and prequestics for watching this video


    """

    