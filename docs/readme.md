Project Plan: Student Engagement Tracker
This project outlines the design for a Student Engagement Tracker that turns a PDF of student-club memberships into an interactive engagement graph. The system detects pairs of students who are not directly connected but share mutual connections, then uses LangChain to propose tailored activities (joint events, peer mentoring, projects) to bridge these gaps. The solution includes a D3.js-based frontend prototype for visualization, clear FastAPI/Flask API contracts for backend communication, NetworkX for graph logic, and a structured LangChain prompt template for generating AI-powered suggestions.

<!-- tailwindcss: <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script> -->


Student Engagement Tracker
Overview
The Student Engagement Tracker is a full-stack web application designed for educational administrators to visualize and enhance student connectivity. The application ingests a PDF of student-club memberships, constructs an interactive social network graph, identifies "engagement gaps" between students, and provides template-based suggestions for activities like collaborative projects and peer mentoring to bridge these gaps.

This tool empowers administrators to move from raw data to actionable insights, fostering a more integrated and collaborative campus community.

Features
PDF Parsing: Upload a simple PDF file with student names and their club affiliations to automatically build the dataset.

Interactive Network Visualization: A dynamic force-directed graph built with D3.js displays students (circles) and clubs (squares) as distinct nodes, providing a clear map of the social landscape.

Engagement Gap Analysis: The system automatically identifies pairs of students who are not directly connected but share mutual connections, highlighting them as opportunities for intervention.

Actionable Suggestions: For any identified engagement gap, the system generates specific, contextual activities (e.g., cross-club events, peer mentoring) to encourage interaction.

Dynamic Data Management: Interactively add new students and assign them to existing clubs directly through the UI.

PDF Export: Download the current student membership list as a formatted PDF at any time.

Tech Stack
Frontend:

HTML5

TailwindCSS: For a modern, utility-first design system.

D3.js: For powerful and interactive data visualizations.

jsPDF: For client-side PDF generation.

Backend:

Python 3.10+

FastAPI: For a high-performance, modern web framework.

Uvicorn: As the ASGI server.

NetworkX: For graph creation, manipulation, and analysis.

PyPDF2: For robust PDF text extraction.

Project Structure
/
├── backend/
│   ├── app/
│   │   ├── services/       # Business logic for parsing, graph, suggestions
│   │   ├── api.py          # API endpoint definitions
│   │   ├── main.py         # FastAPI application entrypoint
│   │   └── models.py       # Pydantic data models
│   └── requirements.txt
└── frontend/
    └── student_engagement_tracker_v2.html # Single-file frontend application

Setup and Installation
Prerequisites
Python 3.10 or higher

A web browser

1. Backend Setup
Navigate to the backend directory:

cd backend

Create and activate a virtual environment:

# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate

Install the required dependencies:

pip install -r requirements.txt

Run the server:

uvicorn app.main:app --reload

The backend will now be running at http://127.0.0.1:8000. Keep this terminal window open.

2. Frontend Setup
Navigate to the frontend/ directory.

Open the student_engagement_tracker_v2.html file in your web browser.

The application should now be fully functional.

How to Use
Upload Data: Drag and drop a PDF file onto the upload zone or click to select one. The PDF should contain lines in the format Student Name -> Club 1, Club 2.

Visualize: The network graph will automatically render, showing students and clubs as distinct nodes.

Analyze: Observe the connections. Solid lines show direct membership, while dashed yellow lines indicate an engagement gap.

Get Suggestions:

Click on a dashed yellow line to get suggestions for connecting the two students.

Click on the "Suggest Club ✨" button next to a student's name in the data list to get a recommendation for a new club and a specific member to connect with.

Manage Data: Use the forms in the left-hand panel to add new students and assign them to clubs. The graph will update automatically.

Export: Click the "Download as PDF" button to save the current dataset.