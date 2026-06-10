# 📹 Video to Blog with Agent MICROSERVICE CAN BE INTEGRATED

Convert long YouTube videos into engaging, concise blog posts automatically using AI-powered agents.

## 🎯 Project Purpose

This project transforms long-form video content (YouTube videos) into well-structured, presentation-ready blog posts. Instead of watching hour-long videos, users can now:

- ✅ Extract video transcript 
- ✅ Generate intelligent summaries with key points
- ✅ Create SEO-friendly blog titles
- ✅ Produce comprehensive blog articles
- ✅ Receive feedback for continuous improvement

Perfect for content creators, marketers, and learners who want to repurpose video content into written formats.

---

## 🏗️ Architecture Overview

The application uses **LangGraph** with a multi-node agent architecture to process videos sequentially:

```
YouTube Video URL → Extract Transcript → Summarize Content → Generate Title
                                              ↓
                                        Generate Blog → Generate Feedback
```

Each node processes the state and passes it to the next node in the pipeline.

---

## 📊 State Management with LangGraph

The `BlogState` TypedDict defines all data flowing through the pipeline:

```python
class BlogState(TypedDict):
    url: str                    # YouTube video URL
    transcript: Optional[str]   # Raw video transcript
    summary: Optional[str]      # Summarized content
    title: Optional[str]        # Generated blog title
    blog: Optional[str]         # Complete blog post
    feedback: Optional[str]     # AI feedback on the blog
    error: Optional[str]        # Error messages if any
```

### Why State Management is Critical

- **Data Pipeline**: Each node receives the complete state and only modifies relevant fields
- **Context Preservation**: All previous processing results are available to subsequent nodes
- **Error Tracking**: Errors are captured without breaking the pipeline
- **Auditability**: Complete record of transformations at each step

---

## 🔄 Processing Pipeline

### 1️⃣ **Transcript Node** (`node_fetch_transcript`)
- Extracts video ID from YouTube URL
- Downloads full transcript using YouTube Transcript API
- Saves transcript to `src/data/transcript.txt`
- Returns: `{"transcript": full_text}`

**Example Transcript Structure:**
```json
{
  "text": "Hello everyone, welcome to this tutorial...",
  "start": 0.0,
  "duration": 2.5
}
```

### 2️⃣ **Summarization Node** (`summarise_transcript`)
- Uses Google Gemini LLM to summarize the transcript
- Extracts key points and important facts
- Removes filler content
- Returns: `{"summary": concise_summary}`

### 3️⃣ **Blog Generation Node** (`Blog_generation`)
- Generates SEO-friendly title
- Creates comprehensive blog post from summary
- Formats content for readability
- Returns: `{"title": blog_title, "blog": blog_content}`

### 4️⃣ **Feedback Node** (`feedback_generation`)
- Analyzes the generated blog
- Provides constructive feedback
- Suggests improvements
- Returns: `{"feedback": improvement_suggestions}`

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Google Gemini API Key
- YouTube transcript access

### Installation

1. **Clone the repository:**
```bash
git clone https://github.com/muthurajeshkumarofficial-sketch/Video_to_blog_with_agent.git
cd Video_to_blog_with_agent
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/Scripts/activate  # Windows
# or
source venv/bin/activate  # macOS/Linux
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables:**
```bash
# Create .env file
echo GEMINI_API_KEY=your_api_key_here > .env
```

---

## 🌐 API Endpoints

### POST `/generate`
Convert a YouTube video to a blog post.

**Request:**
```json
{
  "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
  "feedback": ""
}
```

**Response (Server-Sent Events):**
```
data: {"node": "transcript", "data": {"transcript": "..."}}
data: {"node": "summarise", "data": {"summary": "..."}}
data: {"node": "generate_blog", "data": {"title": "...", "blog": "..."}}
data: {"node": "feedback_about_blog", "data": {"feedback": "..."}}
data: [DONE]
```

### GET `/`
Serves the frontend UI for blog generation.

---

## 📁 Project Structure

```
Video_to_blog_with_agent/
├── src/
│   ├── main.py                          # FastAPI entry point
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── nodes.py                     # Processing nodes
│   │   ├── state.py                     # State definition
│   │   ├── stategraph.py                # Graph orchestration
│   │   └── tool.py                      # YouTube transcript tool
│   ├── config/
│   │   ├── __init__.py
│   │   └── env_config.py                # Environment & validation
│   ├── llm/
│   │   ├── __init__.py
│   │   └── gemini_llm_creation.py       # Gemini LLM setup
│   ├── prompts/
│   │   ├── __init__.py
│   │   └── prompts.py                   # LLM prompts
│   ├── data/
│   │   └── transcript.txt               # Generated transcripts
│   └── template/
│       └── index.html                   # Frontend UI
├── requirements.txt                     # Dependencies
└── README.md                            # This file
```

---

## 🔧 Configuration

### Environment Variables

```bash
GEMINI_API_KEY=your_google_gemini_api_key
```

### LLM Configuration

Default model: `gemini-2.5-flash-lite`
Temperature: `0` (deterministic output)

---

## 🐛 Debugging

All modules include comprehensive logging for debugging:

```python
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
```

**Log Format:** `%(asctime)s || %(filename)s || %(levelname)s || %(message)s`

Run with debug logging:
```bash
python -m src.main
```

Check console output for detailed processing information at each node.

---

## 📝 Usage Example

```python
from src.agents.stategraph import blog_graph

# Initialize state
initial_state = {
    "url": "https://www.youtube.com/watch?v=VIDEO_ID",
    "feedback": "",
    "transcript": None,
    "summary": None,
    "title": None,
    "blog": None,
    "error": None,
}

# Process through the graph
for step in blog_graph.stream(initial_state):
    node_name = list(step.keys())[0]
    print(f"Processing: {node_name}")
    print(step[node_name])
```

---

## 🎨 Frontend Features

The web interface (`src/template/index.html`) includes:

- YouTube URL input form
- Real-time processing status updates
- Streaming node outputs
- Blog preview
- Copy-to-clipboard functionality

---

## 🤖 How It Works Under the Hood

1. **Graph Compilation**: LangGraph compiles the state graph with all nodes and edges
2. **Stream Processing**: Uses `.stream()` method to process node-by-node
3. **State Mutations**: Each node returns a dictionary that updates the state
4. **Server-Sent Events**: Real-time updates sent to frontend via SSE
5. **Error Handling**: Errors captured in state and returned to user

---

## ⚙️ Technologies Used

- **FastAPI** - Web framework
- **LangGraph** - Agent orchestration
- **Google Gemini** - LLM for content generation
- **YouTube Transcript API** - Transcript extraction
- **Uvicorn** - ASGI server
- **Python 3.8+** - Programming language

---

## 🚦 Running the Application

### Development
```bash
python -m src.main
```
Server runs on `http://localhost:8000`

### Production
```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

---

## 📈 Future Enhancements

- [ ] Support for multiple languages
- [ ] Batch processing multiple videos
- [ ] Custom prompt templates
- [ ] Email notifications
- [ ] Database storage for generated blogs
- [ ] Advanced formatting options (Markdown, HTML, PDF)
- [ ] Analytics and metrics dashboard

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests.

---

## 📄 License

This project is open source and available under the MIT License.

---

## 👨‍💻 Author

**Muthu Rajesh Kumar**  
GitHub: [@muthurajeshkumarofficial-sketch](https://github.com/muthurajeshkumarofficial-sketch)

---

## ❓ FAQ

**Q: How long does it take to convert a video?**  
A: Depends on video length and Gemini API response time. Typically 2-5 minutes.

**Q: Can I use this with other video platforms?**  
A: Currently supports YouTube. Other platforms can be added with their respective APIs.

**Q: Is there a cost?**  
A: Yes, you need a Google Gemini API key with appropriate credits.

---

## 🆘 Support

For issues and questions, please open an issue on GitHub.