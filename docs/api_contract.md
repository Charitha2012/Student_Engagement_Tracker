API Contract: Student Engagement Tracker
This document defines the API endpoints, requests, and response formats for the backend service.

Endpoints
1. POST /api/upload
Uploads a PDF file containing student club memberships, parses it, and returns the structured student-to-club mappings.

Request:

Method: POST

Endpoint: /api/upload

Content-Type: multipart/form-data

Body:

file: The PDF file to be processed.

Response (Success - 200 OK):

Content-Type: application/json

Body: A JSON object containing the parsed student-club mappings.

Example parsed_mappings JSON Response:

{
  "students": {
    "Student A": ["Technical Club"],
    "Student B": ["Dance Club"],
    "Student C": ["Technical Club", "Dance Club"],
    "Student D": ["Music Club", "Technical Club"],
    "Student E": ["Dance Club", "Art Club"]
  }
}

Response (Error - 400 Bad Request):

{
  "detail": "Invalid file type. Please upload a PDF."
}

2. GET /api/graph
Returns the graph data derived from the last uploaded PDF. This data is structured for frontend visualization libraries like D3.js. It includes nodes (students), edges (shared club memberships), and suggested edges (engagement gaps).

Request:

Method: GET

Endpoint: /api/graph

Response (Success - 200 OK):

Content-Type: application/json

Body: A JSON object representing the student graph.

Example graph_api JSON Response:

{
  "nodes": [
    { "id": "Student A", "clubs": ["Technical Club"] },
    { "id": "Student B", "clubs": ["Dance Club"] },
    { "id": "Student C", "clubs": ["Technical Club", "Dance Club"] },
    { "id": "Student D", "clubs": ["Music Club", "Technical Club"] }
  ],
  "edges": [
    { "source": "Student A", "target": "Student C" },
    { "source": "Student A", "target": "Student D" },
    { "source": "Student C", "target": "Student D" }
  ],
  "suggested_edges": [
    { "source": "Student A", "target": "Student B" },
    { "source": "Student B", "target": "Student D" }
  ]
}

Response (Error - 404 Not Found):

{
  "detail": "No graph data found. Please upload a PDF first."
}

3. POST /api/suggestions
Receives a pair of students (an engagement gap) and returns AI-generated activity suggestions to connect them.

Request:

Method: POST

Endpoint: /api/suggestions

Content-Type: application/json

Body: A JSON object specifying the student pair.

Example Request Body:

{
  "student_pair": ["Student A", "Student B"]
}

Response (Success - 200 OK):

Content-Type: application/json

Body: A JSON object containing a list of detailed suggestions.

Example suggestions JSON Response:

{
  "pair": ["Student A", "Student B"],
  "suggestions": [
    {
      "title": "Joint Technical + Dance Fusion Workshop",
      "rationale": "Student C shares both clubs with A and B; a fusion event creates cross-club interaction.",
      "effort": "medium",
      "expected_impact": "high",
      "steps": [
        "Invite club leads from both clubs to a planning meeting.",
        "Plan a collaborative performance or project.",
        "Form mixed teams to encourage interaction."
      ]
    },
    {
      "title": "Peer Mentoring Introduction",
      "rationale": "Facilitate a direct connection where students can share skills from their respective domains.",
      "effort": "low",
      "expected_impact": "medium",
      "steps": [
        "Send a joint email introduction facilitated by a faculty advisor.",
        "Suggest an initial coffee meeting to discuss interests.",
        "Provide a list of potential collaborative project ideas."
      ]
    }
  ]
}
