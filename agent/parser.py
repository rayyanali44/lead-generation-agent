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
        """Extract the business type and location from the user's request.

Rules:
- Business should ONLY contain the type of business.
- Location should ONLY contain the city/area/country.
- Never include the location inside Business.
- Return ONLY in this exact format:

Business: <business type>
Location: <location>

Example:

User: Find coffee shops in Karachi

Business: Coffee Shops
Location: Karachi
"""
    ),
    ("human", "{query}")
])


def parse_query(query):
    chain = prompt | llm

    response = chain.invoke({"query": query}).content

    lines = [line.strip() for line in response.split("\n") if line.strip()]

    business = lines[0].replace("Business:", "").strip()
    location = lines[1].replace("Location:", "").strip()

    # remove accidental location duplication
    if location.lower() in business.lower():
        business = business.lower().replace(location.lower(), "").strip()
        business = business.title()

    return business, location