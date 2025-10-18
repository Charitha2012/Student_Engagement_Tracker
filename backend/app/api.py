from fastapi import APIRouter, UploadFile, File, HTTPException, Body
from typing import Dict

from .models import StudentClubMapping, GraphData, SuggestionRequest, SuggestionResponse, SummaryRequest, SummaryResponse, ClubSuggestionRequest, ClubSuggestionResponse
from .services import pdf_parser, graph_service, suggestion_service, summary_service, club_suggestion_service

router = APIRouter()

@router.get("/")
def read_root():
    return {"status": "ok", "message": "Welcome to the Student Engagement Tracker API"}

@router.post("/upload", response_model=StudentClubMapping)
async def upload_pdf(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        student_mappings = pdf_parser.parse_pdf(contents)
        return StudentClubMapping(students=student_mappings)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to parse PDF: {str(e)}")

@router.post("/graph", response_model=GraphData)
async def get_graph(mapping: StudentClubMapping):
    try:
        graph_data = graph_service.build_graph(mapping.students)
        return graph_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate graph data: {str(e)}")

@router.post("/suggestions", response_model=SuggestionResponse)
async def get_suggestions(request: SuggestionRequest):
    try:
        suggestions = suggestion_service.generate_suggestions(
            pair=request.pair,
            mutual_connectors=request.mutual_connectors,
            club_context=request.club_context
        )
        return SuggestionResponse(pair=request.pair, suggestions=suggestions)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get suggestions: {str(e)}")

@router.post("/summary", response_model=SummaryResponse)
async def get_summary(request: SummaryRequest):
    try:
        summary = summary_service.generate_summary(
            student_name=request.student_name,
            clubs=request.clubs,
            connections=[] 
        )
        return SummaryResponse(summary=summary)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate summary: {str(e)}")

@router.post("/suggest-club", response_model=ClubSuggestionResponse)
async def suggest_new_club(request: ClubSuggestionRequest):
    try:
        suggestion = club_suggestion_service.suggest_club(
            student_name=request.student_name,
            existing_clubs=request.existing_clubs,
            all_student_data=request.all_student_data
        )
        return ClubSuggestionResponse(suggestion=suggestion)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to suggest club: {str(e)}")