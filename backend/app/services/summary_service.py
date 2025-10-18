import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field
from typing import List, Dict

# --- Pydantic Models for Structured Output ---
class Suggestion(BaseModel):
    title: str = Field(description="A short, catchy title for the activity.")
    rationale: str = Field(description="A brief explanation of why this activity is a good fit.")
    effort: str = Field(description="Estimated effort required (low, medium, or high).")
    expected_impact: str = Field(description="Expected engagement impact (low, medium, or high).")
    steps: List[str] = Field(description="Three actionable steps to organize the activity.")

class SuggestionList(BaseModel):
    suggestions: List[Suggestion]

# --- Main Service Function ---
def generate_suggestions(pair: list[str], mutual_connectors: list[str], club_context: dict) -> List[Dict]:
    """
    Generates AI-powered engagement suggestions for a pair of students.
    """
    if not os.getenv("GEMINI_API_KEY"):
        raise ValueError("GEMINI_API_KEY not found. Please set the environment variable.")

    # CORRECTED: Updated to a current, valid model name
    llm = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.7)

    parser = JsonOutputParser(pydantic_object=SuggestionList)

    prompt_template = """
    You are an expert student engagement coordinator at a university.
    Your task is to generate 3 creative and concrete activity suggestions to connect two students who don't share any clubs.

    CONTEXT:
    - Student Pair: {student_a} and {student_b}
    - They are connected by mutual friends: {connectors}
    - Club Memberships:
      - {student_a} is in: {clubs_a}
      - {student_b} is in: {clubs_b}

    INSTRUCTIONS:
    - Generate exactly 3 distinct suggestions.
    - For each suggestion, provide a title, a brief rationale, estimated effort (low, medium, high), expected impact (low, medium, high), and exactly 3 actionable steps.
    - Ensure the suggestions are realistic and suitable for a campus environment.
    - Format your response as a JSON object that strictly follows this schema: {json_schema}

    YOUR RESPONSE:
    """

    prompt = PromptTemplate(
        template=prompt_template,
        input_variables=["student_a", "student_b", "connectors", "clubs_a", "clubs_b"],
        partial_variables={"json_schema": parser.get_format_instructions()}
    )

    student_a, student_b = pair[0], pair[1]
    clubs_a = club_context.get(student_a, [])
    clubs_b = club_context.get(student_b, [])

    chain = prompt | llm | parser

    try:
        response = chain.invoke({
            "student_a": student_a,
            "student_b": student_b,
            "connectors": ", ".join(mutual_connectors) if mutual_connectors else "None",
            "clubs_a": ", ".join(clubs_a) if clubs_a else "None",
            "clubs_b": ", ".join(clubs_b) if clubs_b else "None",
        })
        # The parser returns a dictionary, we need the list of suggestions inside it.
        return [sugg.dict() for sugg in response['suggestions']]
    except Exception as e:
        print(f"Error calling Gemini API for suggestions: {e}")
        # Provide a fallback or re-raise
        raise RuntimeError(f"Failed to get suggestions from AI model: {e}") from e

