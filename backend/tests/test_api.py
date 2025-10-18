# backend/tests/test_api.py
import unittest
from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient
from app.main import app

# The TestClient allows us to make requests to our FastAPI application in tests
client = TestClient(app)

class TestApi(unittest.TestCase):

    def test_read_root(self):
        response = client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "Welcome to the Student Engagement Tracker API!"})

    def test_get_graph_before_upload(self):
        # Should fail because no PDF has been uploaded yet
        response = client.get("/api/graph")
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json(), {"detail": "No graph data found. Please upload a PDF first."})

    @patch('app.api.pdf_parser.parse_pdf')
    @patch('app.api.graph_service.build_graph')
    def test_upload_pdf_success(self, mock_build_graph, mock_parse_pdf):
        # Mock the service functions to avoid actual PDF parsing and graph building in this unit test
        mock_parse_pdf.return_value = {"Student A": ["Test Club"]}
        mock_build_graph.return_value = MagicMock() # Return a mock object for the graph

        # Create a dummy file in memory
        dummy_file_content = b"dummy pdf content"
        files = {'file': ('test.pdf', dummy_file_content, 'application/pdf')}
        
        response = client.post("/api/upload", files=files)
        
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"students": {"Student A": ["Test Club"]}})
        # Check that our mocked functions were called
        mock_parse_pdf.assert_called_once()
        mock_build_graph.assert_called_once()

    def test_upload_pdf_wrong_file_type(self):
        dummy_file_content = b"dummy text content"
        files = {'file': ('test.txt', dummy_file_content, 'text/plain')}
        
        response = client.post("/api/upload", files=files)
        
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json(), {"detail": "Invalid file type. Please upload a PDF."})

if __name__ == '__main__':
    unittest.main()
