from pydantic import BaseModel
from typing import List, Dict, Optional

class StudentClubMapping(BaseModel):
    students: Dict[str, List[str]]

class Node(BaseModel):
    id: str
    type: str
    clubs: Optional[List[str]] = None

class Edge(BaseModel):
    source: str
    target: str

class MissingLink(BaseModel):
    source: str
    target: str
    mutual_connectors: List[str]

class GraphData(BaseModel):
    nodes: List[Node]
    edges: List[Edge]
    missing_links: List[MissingLink]

class Suggestion(BaseModel):
    title: str
    rationale: str
    effort: str
    expected_impact: str
    steps: List[str]

class SuggestionRequest(BaseModel):
    pair: List[str]
    mutual_connectors: List[str]
    club_context: Dict[str, List[str]]

class SuggestionResponse(BaseModel):
    pair: List[str]
    suggestions: List[Suggestion]

class SummaryRequest(BaseModel):
    student_name: str
    clubs: List[str]

class SummaryResponse(BaseModel):
    summary: str

class ClubSuggestionRequest(BaseModel):
    student_name: str
    existing_clubs: List[str]
    all_clubs: List[str] # This was the field causing the previous error
    all_student_data: Dict[str, List[str]] # This is the new field to fix the current error

class ClubSuggestionResponse(BaseModel):
    suggestion: str

