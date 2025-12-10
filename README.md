# Agentic AI Research Assistant

An autonomous AI-powered research assistant built using LangChain and Claude 3.5 that performs live web search, Wikipedia extraction, structured analysis, and automatic result persistence.

## Developed By
Shashank

## Architecture Overview
1. User enters a research query
2. LLM autonomously decides which tool to invoke (Search / Wikipedia)
3. Data is gathered from live sources
4. Output is structured using a Pydantic schema
5. Final result is automatically saved as both TXT and JSON files

## Tech Stack
- Python
- LangChain
- Claude 3.5 (Anthropic)
- DuckDuckGo Search
- Wikipedia API
- Pydantic
- dotenv

## How to Run
1. Create virtual environment
2. Install dependencies from requirements.txt
3. Add your API keys in .env
4. Run: python main.py

## Key Features
- Autonomous Agentic AI reasoning
- Multi-tool execution
- Structured output validation
- Dual-format persistent storage (TXT + JSON)
