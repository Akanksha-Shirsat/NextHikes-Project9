
import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Default model from .env
DEFAULT_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-120b"
)

# Research report prompt
template = """
You are a financial news research assistant helping an equity research analyst.

Research Query: {query}

News Articles:
{summaries}

Prepare a research report with the following sections:

1. Executive Summary
2. Key News Developments
3. Possible Business and Market Implications
4. Risks and Concerns

Important instructions:
- Use only the information provided in the articles.
- Do not invent facts, figures, dates, or company details.
- Clearly distinguish reported facts from possible implications.
- Do not make unsupported predictions.
- If information is insufficient, mention it clearly.
- Do not provide investment recommendations.
"""

prompt = PromptTemplate(
    template=template,
    input_variables=["query", "summaries"]
)

# Create a LangChain workflow using the selected Groq model
def get_llm_chain(model_name):

    groq = ChatGroq(
        api_key=os.getenv("GROQ_API_KEY"),
        model=model_name,
        temperature=0.2
    )

    llm_chain = prompt | groq | StrOutputParser()

    return llm_chain
