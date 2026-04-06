# Stock Analysis Multi-Agent System

A production-grade agentic AI system for stock analysis built with LangGraph and RAG.

## Architecture

- **Multi-agent**: Parallel fundamental and sentiment analysis agents
- **RAG**: Retrieval from RIL 2024-25 Annual Report via ChromaDB
- **Hybrid Search**: Vector + BM25 with RRF fusion
- **Human-in-the-loop**: Compliance approval gate with checkpointing
- **Security**: Fernet encryption for sensitive fields

## Tech Stack

LangGraph · OpenAI GPT-4o · ChromaDB · LangSmith · Pydantic · SQLite

## Setup

\```bash
pip install -r requirements.txt
cp .env.example .env # add your API keys
python -m rag.setup # index the annual report
python main.py # run the agent
\```
