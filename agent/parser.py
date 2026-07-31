from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from config import GROQ_API_KEY, MODEL


llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model=MODEL,
)


prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "Extract the business type and location from the user's request. "
        "Return ONLY in this format:\n"
        "Business: <business type>\n"
        "Location: <location>"
    ),
    ("human", "{query}")
])


def parse_query(query):
    chain = prompt | llm

    response = chain.invoke({"query": query}).content

    lines = response.split("\n")

    business = lines[0].replace("Business:", "").strip()
    location = lines[1].replace("Location:", "").strip()

    return business, location