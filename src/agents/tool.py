# # Converting the youtube url that is given to the transcript into text 

# from src.llm.gemini_llm_creation import llm
# from youtube_transcript_api import YouTubeTranscriptApi
# from langchain.tools import tool
# import re
# import os



# class Tool1:
#     def url_get(url :str) -> str:
#         try:
#             match=re.search(r"(?:v=|youtu\.be/)([a-zA-Z0-9_-]{11})", url)
#             if not match:
#                 raise ValueError("Invalid YouTube URL")
            
#             return match.group(1)
        
#         except Exception as e:
#             return f"error occured in {e}"
        



#     #tool 1 -defining the transcriber to get the transcription of the video

#     @tool
#     def transcribe_text_with_youtube_url(url:str) -> str:

#         """

#          Getting the url that posted by the user and get the video transcription by the YouTubeTranscriptApi
#         """

#         try:


#             video_id=Tool1.url_get(url)
#             transcript=YouTubeTranscriptApi.get_transcript(video_id)

#             full_text=" ".join(chunk["text"] for chunk in transcript)

#             with open("src.data.transcript.txt",mode="w",encoding="utf-8") as file:
#                 file.write(full_text)
                

#             return full_text
#         except Exception as e:
#             return f"the issue occured in {e}"
        
# Tool_1=Tool1()




import logging
import os
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound, VideoUnavailable
from langchain.tools import tool
import re

# Logger setup
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
formatter = logging.Formatter(
    "%(asctime)s || %(filename)s || %(levelname)s || %(message)s"
)
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)

logger.debug("Tool module initialized")

ytt_api = YouTubeTranscriptApi()  # module-level instance
logger.debug("YouTubeTranscriptApi instance created")

def url_get(url: str) -> str:
    logger.debug(f"Extracting video ID from URL: {url}")
    try:
        match = re.search(r"(?:v=|youtu\.be/)([a-zA-Z0-9_-]{11})", url)
        if not match:
            logger.warning(f"Invalid YouTube URL format: {url}")
            raise ValueError("Invalid YouTube URL")
        video_id = match.group(1)
        logger.debug(f"Successfully extracted video ID: {video_id}")
        return video_id
    except Exception as e:
        logger.error(f"Error extracting video ID: {str(e)}")
        return f"error occured in {e}"

@tool
def transcribe_text_with_youtube_url(url: str) -> str:
    """
    Getting the url that posted by the user and get the video transcription by the YouTubeTranscriptApi
    """
    logger.info(f"Starting transcription for URL: {url}")
    try:
        video_id = url_get(url)
        logger.debug(f"Fetching transcript for video ID: {video_id}")
        transcript = ytt_api.fetch(video_id, languages=['en'])
        logger.info(f"Transcript fetched successfully. Total chunks: {len(transcript)}")
        
        full_text = " ".join(chunk.text for chunk in transcript)
        logger.debug(f"Full transcript length: {len(full_text)} characters")

        os.makedirs("src/data", exist_ok=True)
        with open("src/data/transcript.txt", mode="w", encoding="utf-8") as file:
            file.write(full_text)
        logger.info("Transcript saved to src/data/transcript.txt")

        return full_text

    except Exception as e:
        logger.error(f"Error occurred during transcription: {str(e)}")
        return f"the issue occured in {e}"

# Keep Tool_1 as a simple namespace so your import in nodes.py doesn't break
class Tool_1:
    pass

Tool_1.transcribe_text_with_youtube_url = transcribe_text_with_youtube_url
logger.info("Tool_1 class initialized with transcribe_text_with_youtube_url method")