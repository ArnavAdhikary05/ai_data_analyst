# Extract Schema
from sqlalchemy import create_engine, inspect
import json
import sqlite3
import re
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import OllamaLLM

db_url = "sqlite:///amazon.db" #passing the database through URL

def extract_schema(db_path):
    engine = create_engine(f"sqlite:///{db_path}") 

    inspector = inspect(engine)
    tables = inspector.get_table_names()

    schema = ""

    for table in tables:
        columns = inspector.get_columns(table)
        schema += f"\nTable: {table}\n"
        for col in columns:
            schema += f"{col['name']} ({col['type']})\n"

    return schema
# Text to SQL(DeepSeek with OLLAMA)

def text_to_sql(schema, prompt):
    SYSTEM_PROMPT = """
        You are an expert SQL generator. Given a database schema and a user prompt, generate a valid SQL query that answers the prompt. 
        Only use the tables and columns provided in the schema. ALWAYS ensure the SQL syntax is correct and avoid using any unsupported features. 
        Output only the SQL as your response will be directly used to query data from the database. No preamble please. Do not use <think> tags.
        """
    prompt_template = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("user","Schema:\n{schema}\n\nQuestion: {user_prompt}\n\nSQL Query:")
    ])

    model = OllamaLLM(model="deepseek-r1:8b")
    # model = OllamaLLM(model="llama3:latest")
    chain = prompt_template | model
    raw_response = chain.invoke({"schema": schema, "user_prompt": prompt})
    cleaned_response = re.sub(r"<think>.*?</think>", "", raw_response, flags=re.DOTALL)
    return cleaned_response.strip()


def get_data_from_database(prompt, db_path):
    schema = extract_schema(db_path) 
    sql_query = text_to_sql(schema, prompt)

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    try:
        res = cursor.execute(sql_query)
        results = res.fetchall()
        conn.close()
        return results

    except Exception as e:
        conn.close()
        return f"Error: {str(e)}"