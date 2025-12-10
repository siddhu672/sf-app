# ai_assistant.py
import snowflake.connector
from ollama import chat

# Snowflake connection details
SNOWFLAKE_CONFIG = {
    "user": "MONESH",
    "password": "GGBUKrdwDEV67$$$",
    "account": "LPHZLET-MJ21620",
    "role": "ACCOUNTADMIN",
    "warehouse": "COMPUTE_WH",
    "database": "AI_ASSISTANT_DB",
    "schema": "CONFIG"
}

MODEL_NAME = "llama2:latest"  # pick from ollama list

def run_snowflake_query(sql):
    try:
        conn = snowflake.connector.connect(**SNOWFLAKE_CONFIG)
        cs = conn.cursor()
        cs.execute(sql)
        result = cs.fetchall()
        cs.close()
        conn.close()
        return result
    except Exception as e:
        return f"Snowflake Error: {str(e)}"

def process(user_input: str):
    """
    Processes user input: 
    - Runs Snowflake queries if input is SQL-like.
    - Otherwise sends input to Ollama AI and returns **only the text content**.
    """
    # Check if the user input is SQL-like
    if user_input.strip().lower().startswith(("select", "show", "describe")):
        return run_snowflake_query(user_input)

    # Otherwise, send to Ollama AI
    response = chat(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": user_input}]
    )

    # Extract only the AI's message content
    if hasattr(response, "message") and hasattr(response.message, "content"):
        return response.message.content
    else:
        return "No response from AI."
