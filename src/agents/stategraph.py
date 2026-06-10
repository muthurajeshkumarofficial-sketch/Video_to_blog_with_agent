# THis is flow of the langgraph where all node are connected for the process to happen

import logging
from langgraph.graph import StateGraph, START, END
import os

# Logger setup
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
formatter = logging.Formatter(
    "%(asctime)s || %(filename)s || %(levelname)s || %(message)s"
)
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)
logger.addHandler(console_handler) 


from src.agents.state import BlogState

from src.agents.nodes import (
    node_fetch_transcript,
    summarise_transcript,
    Blog_generation,
    feedback_generation
)


def build_graph():
    logger.info("Building state graph")
    graph = StateGraph(BlogState)

    # Nodes for the application to work
    logger.debug("Adding nodes to graph")
    graph.add_node("transcript", node_fetch_transcript)
    graph.add_node("summarise", summarise_transcript)
    graph.add_node("generate_blog", Blog_generation)
    graph.add_node("feedback_about_blog", feedback_generation)
    logger.debug("All nodes added successfully")

    # Edges to connect the node
    logger.debug("Adding edges to graph")
    graph.add_edge(START, "transcript")
    graph.add_edge("transcript", "summarise")
    graph.add_edge("summarise", "generate_blog")
    graph.add_edge("generate_blog", "feedback_about_blog")
    graph.add_edge("feedback_about_blog", END)
    logger.debug("All edges added successfully")

    logger.info("State graph built and compiled")
    return graph.compile()


blog_graph = build_graph()
logger.info("Blog graph initialized and ready for use")



if __name__=="__main__":

    # works on the jupyter notebook
    from IPython.display import Image,display
    display(Image(blog_graph.get_graph().draw_mermaid_png()))

