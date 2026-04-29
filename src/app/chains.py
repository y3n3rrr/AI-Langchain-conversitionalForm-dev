import os
from pathlib import Path
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from src.app.models import PersonalDetails

ROOT = Path(__file__).resolve().parents[2]


def build_personal_details_chain(model: str = "gpt-4o-mini", temperature: float = 0):
    load_dotenv(ROOT / ".env")
    api_key = os.getenv("OPENAI_API_KEY")
    return ChatOpenAI(
        temperature=temperature,
        model=model,
        api_key=api_key,
    ).with_structured_output(PersonalDetails)


def extract_personal_details(text: str) -> PersonalDetails:
    chain = build_personal_details_chain()
    return chain.invoke(text)