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

logger.debug("Nodes module initialized")

# from src.agents.tool import Tool_1
# import os
# from src.llm.gemini_llm_creation import llm
# from src.agents.state import BlogState
# from src.prompts.prompts import (
#     summarize_prompt , blog_generation_prompt,title_generation_prompt,feedback_generation_prompt)


# # Node -1 Fetch Transcript 



# def node_fetch_transcript(state: BlogState):
#     try:
#         tool_func = Tool_1.transcribe_text_with_youtube_url
#         transcript = tool_func.invoke({"url": state["url"]})
        
#         # Check if transcript contains an error message
#         if transcript.startswith("Error:"):
#             return {"error": transcript}
        
#         return {"transcript": transcript}
#     except Exception as e:
#         return {"error": f"Failed to fetch transcript: {str(e)}"}
    

# # Node 2 Summarise the transcript into the perfect context 


# def summarise_transcript(state:BlogState):

#     try:

#         if state.get("transcript") is None:
#             raise ValueError("the transcript is missing ")
        

        
#         transcript=state["transcript"]


#         prompt_for_summarize=summarize_prompt(transcript)



#         response_text_from_llm=llm.invoke(prompt_for_summarize)


#         response=response_text_from_llm.content


#         return {"summary":response}
    

#     except Exception as e:
#         return f"Error occurred in the {e}"


# # Node 3 For Creating the Blog and giving the output 


# def Blog_generation(state:BlogState):

#     if state.get('summary') is None:
#         raise ValueError("The summary is empty")
    
#     summary=state["summary"]


#     blog_prompt=blog_generation_prompt(summary)
#     title_prompt=title_generation_prompt(summary)


#     blog=llm.invoke(blog_prompt)
#     title=llm.invoke(title_prompt)

#     return {"title":title.content,"blog":blog.content}


# #Node 4 For Feedback generation with the blog and title 


# def feedback_generation(state:BlogState):

#     try:
#         title,summary=state["title"],state["summary"]

#         feedback_prompt=feedback_generation_prompt(title,summary)


#         resp=llm.invoke(feedback_prompt)


#         return {"feedback":resp.content}
    
#     except Exception as e:
#         return f"Error occur in {e}"
    

    







from src.agents.tool import Tool_1
from src.llm.gemini_llm_creation import llm
from src.agents.state import BlogState
from src.prompts.prompts import (
    summarize_prompt, blog_generation_prompt, 
    title_generation_prompt, feedback_generation_prompt
)
from src.config.env_config import logger


def node_fetch_transcript(state: BlogState):
    try:
        tool_func = Tool_1.transcribe_text_with_youtube_url
        transcript = tool_func.invoke({"url": state["url"]})
        logger.info("Node 1 is intitalized")

        if isinstance(transcript, str) and transcript.startswith("the issue"):
            return {"error": transcript}

        return {"transcript": transcript}
    except Exception as e:
        logger.info(f"error occured in NODE 1 -> {e}")
        return {"error": f"Failed to fetch transcript: {str(e)}"}


def summarise_transcript(state: BlogState):
    try:
        logger.info("inside the NODE 2 for summarization")
        if not state.get("transcript"):
            logger.warning("The transcription of the youtube video is missing ")
            return {"error": "Transcript is missing"}   # ✅ dict, not raise

        transcript = state["transcript"]
        prompt_for_summarize = summarize_prompt(transcript)
        response_text_from_llm = llm.invoke(prompt_for_summarize)
        response = response_text_from_llm.content


        logger.info("summary is generated")
        return {"summary": response}

    except Exception as e:
        logger.warning(f"error occured {e}")
        return {"error": f"Error occurred in summarise: {str(e)}"}  # ✅ dict


def Blog_generation(state: BlogState):
    try:
        logger.warning("summary is not received from the NODE 2")
        if not state.get("summary"):
            return {"error": "Summary is missing"}      # ✅ dict, not raise

        summary = state["summary"]
        blog_prompt = blog_generation_prompt(summary)
        title_prompt = title_generation_prompt(summary)
        logger.info("blog is generating ")
        blog = llm.invoke(blog_prompt)
        title = llm.invoke(title_prompt)
        logger.info("blog generated")
        return {"title": title.content, "blog": blog.content}

    except Exception as e:
        return {"error": f"Error occurred in blog generation: {str(e)}"}


def feedback_generation(state: BlogState):
    try:
        title, summary = state["title"], state["summary"]
        feedback_prompt = feedback_generation_prompt(title, summary)
        resp = llm.invoke(feedback_prompt)

        return {"feedback": resp.content}

    except Exception as e:
        return {"error": f"Error occurred in feedback: {str(e)}"}   # ✅ dict
    





