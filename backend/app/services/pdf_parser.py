import io
import re
from typing import Dict, List
from pypdf import PdfReader

def parse_pdf(file_contents: bytes) -> Dict[str, List[str]]:
    """
    Parses the content of a PDF file to extract student-club mappings.

    Args:
        file_contents: The raw byte content of the PDF file.

    Returns:
        A dictionary mapping student names to a list of their clubs.
    """
    student_clubs: Dict[str, List[str]] = {}
    try:
        # Wrap the byte content in a stream that pypdf can read
        pdf_stream = io.BytesIO(file_contents)
        reader = PdfReader(pdf_stream)
        
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"

        # Regex to handle different separators like ->, :, and commas/semicolons/and/&
        lines = text.strip().split('\n')
        for line in lines:
            line = line.strip()
            if not line:
                continue

            # Split student from clubs using common separators
            parts = re.split(r'\s*->\s*|\s*:\s*|→', line, 1)
            if len(parts) == 2:
                student_name = parts[0].strip()
                clubs_str = parts[1].strip()
                
                # Split clubs using commas, semicolons, 'and', or '&'
                club_list = [c.strip() for c in re.split(r',\s*|;\s*|\s+and\s+|\s*&\s*', clubs_str) if c.strip()]
                
                if student_name in student_clubs:
                    student_clubs[student_name].extend(club_list)
                else:
                    student_clubs[student_name] = club_list

    except Exception as e:
        print(f"Error parsing PDF: {e}")
        raise ValueError(f"Failed to parse PDF: {e}") from e

    return student_clubs

