Developer Implementation Checklist
A step-by-step guide for building the Student Engagement Tracker.

Phase 1: Backend Setup & Core Logic
[ ] Setup Project: Initialize a FastAPI or Flask project with a virtual environment.

[ ] Install Dependencies:

fastapi / flask

uvicorn (for FastAPI)

pypdf2 or pdfplumber for PDF text extraction.

networkx for graph manipulation.

langchain and openai (or other LLM provider) SDK.

[ ] API Stubbing: Create the three main endpoint stubs (/upload, /graph, /suggestions) that return mock data.

[ ] PDF Parsing Module:

[ ] Implement a function to open a PDF and extract text from each page.

[ ] Add logic to parse lines, supporting formats like Student -> Club1, Club2 and Student: Club1 & Club2.

[ ] In-Memory Store: Create a simple singleton or global variable to store the parsed_mappings and the networkx_graph after an upload.

Phase 2: Graph Construction & Gap Detection
[ ] Graph Building Module:

[ ] Create a function that takes parsed_mappings as input.

[ ] Add each student as a node with their clubs as an attribute.

[ ] Iterate through all pairs of students. If they share a club, add an edge between them.

[ ] Gap Detection Logic:

[ ] Implement a function to find all pairs of nodes (u, v) that are not connected by an edge.

[ ] For each unconnected pair, find paths of length 2 (i.e., u -> w -> v).

[ ] Integrate into /graph Endpoint:

[ ] Ensure the endpoint builds the graph, detects gaps, and returns a D3-compatible JSON (nodes, edges, suggested_edges).

Phase 3: LangChain Integration
[ ] Setup LangChain: Configure the LLM provider and API key.

[ ] Prompt Template:

[ ] Create a PromptTemplate class using the provided template.

[ ] /suggestions Endpoint Logic:

[ ] When called, retrieve the relevant context for the student pair from the stored graph (clubs, mutual connectors).

[ ] Populate the prompt template with this context.

[ ] Chain the prompt to the LLM and return the structured suggestions.

Phase 4: Frontend Development
[ ] File Upload UI: Implement the drag-and-drop and file selection UI from the prototype.

[ ] API Calls:

[ ] On file upload, POST to /upload and handle the response.

[ ] After a successful upload, automatically GET from /graph.

[ ] D3 Graph Visualization:

[ ] Use the data from /graph to render the nodes and links.

[ ] Style direct edges and suggested edges differently.

[ ] Suggestions Panel:

[ ] On suggested edge click, POST to /suggestions.

[ ] Render the returned suggestions in the UI panel.

Phase 5: Finalization & Deployment
[ ] Error Handling: Add robust error handling for failed uploads, parsing errors, and API failures.

[ ] Security: Add file size limits and type validation for uploads.

[ ] Testing: Write unit tests for the PDF parser and graph logic and integration tests for the API.

[ ] Deployment: Document the steps to run the backend server and serve the frontend HTML file.