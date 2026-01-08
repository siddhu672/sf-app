# ai_assistant.py
import snowflake.connector
from groq import Groq

# --------------- hard-coded secrets (local only) ---------------
GROQ_API_KEY = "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"
SNOWFLAKE_CONFIG = {
    "user": "MONESH",
    "password": "GGBUKrdwDEV67$$$",
    "account": "LPHZLET-MJ21620",
    "role": "ACCOUNTADMIN",
    "warehouse": "COMPUTE_WH",
    "database": "AI_ASSISTANT_DB",
    "schema": "CONFIG"
}

client = Groq(api_key=GROQ_API_KEY)

# Use supported model
MODEL_NAME = "llama-3.3-70b-versatile"
# Or a lighter model if you want speed: MODEL_NAME = "llama-3.1-8b-instant"

def run_snowflake_query(sql: str):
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
    if user_input.strip().lower().startswith(("select", "show", "describe")):
        return run_snowflake_query(user_input)

    try:
        resp = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": user_input}]
        )
        # Access message content properly
        return resp.choices[0].message.content
    except Exception as e:
        return f"Groq API Error: {str(e)}"
