from smolagents import LiteLLMModel

from config import OPENAI_API_KEY, MODEL_NAME


def get_llm():
    return LiteLLMModel(
        model_id=MODEL_NAME,
        api_key=OPENAI_API_KEY,
    )