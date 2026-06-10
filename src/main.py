# THis is main Entry point for the application and where the FASTAPI application lives

import logging
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from dotenv import load_dotenv
import json, os
import uvicorn

# Logger setup
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
formatter = logging.Formatter(
    "%(asctime)s || %(filename)s || %(levelname)s || %(message)s"
)
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)

load_dotenv()
logger.info("Environment variables loaded")

from src.agents.stategraph import blog_graph

app = FastAPI()
app.mount("/template", StaticFiles(directory="src/template"), name="template")
logger.info("FastAPI app initialized with static files mounted")

class GenerateRequest(BaseModel):
    url: str
    feedback: str = ""

@app.post("/generate")
async def generate_blog(req: GenerateRequest):
    logger.info(f"Received generate request for URL: {req.url}")
    initial_state = {
        "url": req.url,
        "feedback": req.feedback,
        "transcript": None,
        "summary": None,
        "title": None,
        "blog": None,
        "error": None,
    }
    
    logger.debug(f"Initial state created: {initial_state}")
    # stream node-by-node updates to frontend
    def event_stream():
        for step in blog_graph.stream(initial_state):
            node_name = list(step.keys())[0]
            node_output = step[node_name]
            logger.debug(f"Processing node: {node_name}")
            yield f"data: {json.dumps({'node': node_name, 'data': node_output})}\n\n"
        logger.info("Blog generation completed successfully")
        yield "data: [DONE]\n\n"
    
    return StreamingResponse(event_stream(), media_type="text/event-stream")

@app.get("/")
async def root():
    from fastapi.responses import FileResponse
    return FileResponse("src/template/index.html")




if __name__=="__main__":
    uvicorn.run("src.main:app",host="0.0.0.0",port=8234)
