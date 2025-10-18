System Sequence Diagram
This diagram illustrates the user flow from uploading a PDF to receiving AI-generated engagement suggestions.

sequenceDiagram
    participant Admin
    participant Frontend (Browser)
    participant Backend (FastAPI/Flask)
    participant GraphLogic (NetworkX)
    participant LangChainAPI

    Admin->>+Frontend: 1. Uploads PDF file
    Frontend->>+Backend: 2. POST /api/upload (file)
    Backend->>Backend: 3. Parse PDF (PyPDF2/pdfplumber)
    Backend-->>-Frontend: 4. Return parsed_mappings JSON
    
    Frontend->>+Backend: 5. GET /api/graph
    Backend->>+GraphLogic: 6. Build Graph from mappings
    GraphLogic->>GraphLogic: 7. Identify direct edges (shared clubs)
    GraphLogic->>GraphLogic: 8. Detect engagement gaps (2-hop paths)
    GraphLogic-->>-Backend: 9. Return graph nodes, edges, suggested_edges
    Backend-->>-Frontend: 10. Return graph_api JSON
    
    Frontend->>Frontend: 11. Render graph (D3.js) & highlight gaps
    Admin->>+Frontend: 12. Clicks on a suggested link (e.g., A-B)
    
    Frontend->>+Backend: 13. POST /api/suggestions (student_pair: ["A", "B"])
    Backend->>GraphLogic: 14. Get context (mutual friends, clubs) for the pair
    GraphLogic-->>-Backend: 15. Return context data
    
    Backend->>+LangChainAPI: 16. Call with formatted prompt (context included)
    LangChainAPI-->>-Backend: 17. Return generated suggestions
    Backend-->>-Frontend: 18. Return suggestions JSON
    
    Frontend->>Frontend: 19. Display suggestions in UI panel
    Admin->>Frontend: 20. Selects an activity to schedule
