import os

from dotenv import load_dotenv

load_dotenv()

MODEL_NAME = os.getenv(
    "OLLAMA_MODEL",
    "llama3.2"
)