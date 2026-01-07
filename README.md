# Movie Data Assistant (NL2SQL)

A powerful AI-powered chatbot that transforms natural language questions into Google BigQuery SQL queries to analyze movie data. Built with Python, LangChain, and Google Gemini.

## 🚀 Features

- **Natural Language to SQL**: Converts everyday English questions into complex BigQuery SQL queries.
- **Context-Aware Memory**: Remembers previous questions to handle follow-up queries naturally (e.g., "What is the highest rated movie?" -> "Who directed it?").
- **Safety First**: Includes a safety validator that restricts execution to `SELECT` statements only, preventing data modification.
- **Conversational Answers**: Returns not just raw data, but a friendly, natural language summary of the results.
- **Robust Error Handling**: Gracefully handles query errors and provides helpful feedback.

## 🛠️ Tech Stack

- **Language**: Python 3.8+
- **LLM**: Google Gemini (via `langchain-google-genai`)
- **Orchestration**: LangChain
- **Database**: Google BigQuery
- **Utilities**: `python-dotenv` for configuration

## 📂 Project Structure

- `main1.py`: The main entry point containing the chatbot logic, prompt templates, and execution loop.
- `memory.py`: a lightweight module for managing conversation history.
- `requirements.txt`: List of Python dependencies.
- `.env`: (Not committed) Configuration file for API keys and database settings.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
