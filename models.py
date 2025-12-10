# models.py

OLLAMA_MODEL = "llama2"  # or your installed local Ollama model

SNOWFLAKE_CONFIG = {
    "user": "MONESH",
    "password": "GGBUKrdwDEV67$$$",
    "account": "LPHZLET-MJ21620",
    "role": "ACCOUNTADMIN",
    "warehouse": "COMPUTE_WH",
    "database": "AI_ASSISTANT_DB",
    "schema": "CONFIG",
}

PROTECTED_KEYWORDS = (
    "alter ",
    "delete ",
    "drop ",
    "truncate ",
    "create or replace "
)
