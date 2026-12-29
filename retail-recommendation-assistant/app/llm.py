import os

from langchain_openai import ChatOpenAI

from app.models import Preferences

PROMPT = (
    "Extract shopping filters from the request. Fill a field only if the shopper "
    "states it. Prices are in Indian rupees.\n\nRequest: {query}"
)


def extract_preferences(query: str) -> Preferences:
    llm = ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"), temperature=0)
    return llm.with_structured_output(Preferences).invoke(PROMPT.format(query=query))
