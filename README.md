<img width="1900" height="948" alt="image" src="https://github.com/user-attachments/assets/fd162214-bc5e-4271-bacd-48d650cda334" />
<img width="1896" height="942" alt="image" src="https://github.com/user-attachments/assets/070395f9-1d4f-49c8-a173-b2d4ffa9b4f8" />






🔬 Multi-Agent AI Research System
Automated web research, intelligent content extraction, structured report generation, and AI-powered review.
A Python application that coordinates specialized AI agents and LangChain pipelines to research a user-provided topic. The system searches the web with Tavily, extracts content from relevant pages using BeautifulSoup, drafts a report with an LLM, and evaluates the report with a critic chain. A Streamlit interface displays each stage and allows users to download the generated report.
✨ Features
Search Agent: Finds relevant web information using Tavily.
Reader Agent: Selects a relevant URL and extracts page content with Requests and BeautifulSoup.
Writer Chain: Produces a structured report with an introduction, key findings, conclusion, and sources.
Critic Chain: Provides a score out of 10, strengths, areas for improvement, and a verdict.
Streamlit Dashboard: Enter topics, view research stages, read the report and feedback, and download the report as Markdown.
Configurable LLM: Uses LangChain's `ChatOpenAI` integration with an appropriately configured OpenAI-compatible endpoint.
🧠 How It Works
Enter a topic in the Streamlit interface.
Search Agent uses Tavily to find relevant information and URLs.
Reader Agent uses the scraping tool to extract detailed content from a selected URL.
Writer Chain combines search results and extracted content into a structured research report.
Critic Chain evaluates the report and provides actionable feedback.
Review and download the generated report.
> **Architecture note:** The Search and Reader components are tool-enabled agents. The Writer and Critic components are LangChain Expression Language (LCEL) chains, not independent tool-using agents. The current workflow runs sequentially.
🛠️ Tech Stack
Technology	Purpose
Python	Core application logic
LangChain	Agent integration, prompt templates, and LCEL chains
LangGraph	Agent execution infrastructure used by LangChain agents
Tavily	Web search
Requests + BeautifulSoup	Website retrieval and HTML parsing
OpenAI-compatible LLM	Report generation and evaluation
Streamlit	Interactive user interface
python-dotenv	Local environment configuration
📁 Project Structure
```text
Multi-Agent-AI-Research-System/
├── app.py               # Streamlit interface
├── agents.py            # Search/Reader agents and Writer/Critic chains
├── tools.py             # Tavily search and website scraping tools
├── pipeline.py          # Optional command-line pipeline orchestrator
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variable template
├── .gitignore           # Files excluded from Git
└── README.md
```
`pipeline.py` is optional if your Streamlit app orchestrates the workflow directly. Adjust filenames if your local project differs.
🚀 Getting Started
1. Clone the repository
```powershell
git clone https://github.com/YOUR_USERNAME/Multi-Agent-AI-Research-System.git
cd Multi-Agent-AI-Research-System
```
Replace `YOUR_USERNAME` with your GitHub username.
2. Create and activate a virtual environment (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
3. Install dependencies
```powershell
pip install -r requirements.txt
```
4. Configure API keys
Copy `.env.example` to `.env` and replace placeholders with your own authorized credentials:
```powershell
Copy-Item .env.example .env
```
Example `.env` values:
```dotenv
TAVILY_API_KEY=your_tavily_api_key
OPENAI_API_KEY=your_authorized_llm_api_key
GENAI_BASE_URL=https://your-authorized-llm-endpoint/v1
GENAI_MODEL=your-supported-model-name
```
Important: `GENAI_BASE_URL` and `GENAI_MODEL` apply only if your `agents.py` reads these variables. For the default OpenAI API, use the configuration supported by your code and provider. Never commit `.env` or real API keys.
5. Start the application
```powershell
streamlit run app.py
```
Open the local URL displayed by Streamlit (typically `http://localhost:8501`).
💡 Example
Research topic: `Applications of Generative AI in Banking`
Expected output format:
Introduction
Key Findings
Conclusion
Sources and URLs
Critic Feedback
Score: X/10
Strengths
Areas to Improve
One-line verdict
The actual findings and score depend on the retrieved content and model response.
⚠️ Limitations
Website scraping may fail for blocked, dynamic, or access-restricted pages.
Search results and LLM-generated claims should be verified against their original sources.
The critic's score is an LLM-generated assessment, not an independent factual accuracy guarantee.
API availability, network restrictions, rate limits, and usage costs depend on the configured providers.
The current pipeline reviews the report but does not automatically rewrite it after feedback.
🔮 Future Improvements
Retrieve and compare multiple full-text sources.
Add citation validation and fact-checking.
Add a revision loop that improves reports based on critic feedback.
Add PDF export, research history, and automated tests.
Add robust retries, timeouts, and observability.
🔐 Security
Keep `.env`, virtual environments, logs, and secrets out of Git.
Rotate any API keys that have been exposed in chats, screenshots, or repositories.
Use only approved endpoints and credentials, especially in corporate environments.
👩‍💻 Project Focus
This project demonstrates practical agentic AI concepts, tool calling, web retrieval, LCEL pipelines, prompt engineering, and Streamlit-based application development.
