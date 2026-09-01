# from langchain_ollama import ChatOllama
# from app.config import MODEL_NAME

# llm = ChatOllama(
#     model=MODEL_NAME,
#     temperature=0
# )

from langchain_openai import AzureChatOpenAI


llm = AzureChatOpenAI(
    azure_endpoint="YOUR_AZURE_ENDPOINT",
    api_key="YOUR_API_KEY",
    api_version="YOUR_API_VERSION",
    azure_deployment="YOUR_MODEL_DEPLOYMENT"
)
