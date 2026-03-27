# NL2SQL Engine
The AI Data Analyst

An AI-powered natural language to SQL query engine that allows users to ask questions about their data in plain English and get instant results.

## Features

- **Natural Language Queries**: Ask questions about your data in plain English
- **Database Upload**: Support for SQLite databases (.db, .sqlite, .sqlite3 files)
- **AI-Powered SQL Generation**: Uses DeepSeek model via Ollama for accurate SQL query generation
- **Streamlit Web Interface**: Clean, user-friendly web interface
- **Schema Extraction**: Automatically analyzes database structure
- **Error Handling**: Robust error handling for invalid queries

## Requirements

- Python 3.10+
- [Ollama](https://ollama.ai/) installed with DeepSeek model:
  ```bash
  ollama pull deepseek-r1:8b
  ```

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd ai-data-analyst
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   # or if using pyproject.toml
   pip install -e .
   ```

3. Ensure Ollama is running with the DeepSeek model.

## Usage

1. Start the Streamlit application:
   ```bash
   streamlit run frontend.py
   ```

2. Open your browser to the provided URL (usually http://localhost:8501)

3. Upload your SQLite database file

4. Enter your question in natural language (e.g., "What are the total sales by category?")

5. Click "Analyze" to get results

## Sample Database

The project includes scripts to create sample databases for testing:

- `create_database.py`: Creates a small sample Amazon-like database
- `create_big_databse.py`: Creates a larger database with more data

Run these scripts to generate sample data:
```bash
python create_database.py
```

## Project Structure

```
├── main.py              # Core NL2SQL logic and database operations
├── frontend.py          # Streamlit web interface
├── create_database.py   # Script to create sample database
├── create_big_databse.py # Script to create larger sample database
├── pyproject.toml       # Project configuration and dependencies
└── README.md           # This file
```

## How It Works

1. **Schema Extraction**: Uses SQLAlchemy to inspect the database structure
2. **Prompt Engineering**: Constructs prompts with schema information for the AI model
3. **SQL Generation**: DeepSeek model generates SQL queries from natural language
4. **Query Execution**: Executes the generated SQL and returns results
5. **Result Display**: Presents results in a user-friendly format

## Dependencies

- `langchain-core`: Core LangChain functionality
- `langchain-ollama`: Ollama integration for LangChain
- `sqlalchemy`: Database operations and schema inspection
- `streamlit`: Web interface framework

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the [MIT License](LICENSE).