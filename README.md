# Research Analyst Agent

A Python CLI tool that searches the web for any topic and generates a structured research report.

## What it does
- Takes a topic as input from the user
- Searches the web using Tavily API
- Analyzes and summarizes findings using Groq (LLaMA 3.3 70B)
- Saves the report as a .txt file

## Tech Used
- Python
- Tavily API (web search)
- Groq API (LLM)
- python-dotenv

## How to Run
1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file with your API keys:

4. Run: `python main.py`
