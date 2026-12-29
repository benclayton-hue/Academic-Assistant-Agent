import os
from bs4 import BeautifulSoup

def get_syllabus_details() -> str:
    """
    Reads all HTML syllabus files in the /syllabuses directory, 
    strips HTML formatting, and returns only the visible text.
    """
    syllabus_dir = "syllabuses"
    all_syllabus_text = []

    if not os.path.exists(syllabus_dir):
        return "The /syllabuses directory does not exist."

    for filename in os.listdir(syllabus_dir):
        if filename.endswith(".html"):
            filepath = os.path.join(syllabus_dir, filename)
            try:
                with open(filepath, "r", encoding="utf-8") as file:
                    html_content = file.read()
                    
                # Parse the HTML and extract only the visible text
                soup = BeautifulSoup(html_content, "html.parser")
                
                # Using a space separator prevents words in adjacent HTML blocks from merging together
                clean_text = soup.get_text(separator=" ", strip=True)
                
                all_syllabus_text.append(f"--- Syllabus for {filename} ---\n{clean_text}\n")
                
            except Exception as e:
                all_syllabus_text.append(f"Failed to read {filename}: {e}\n")

    if not all_syllabus_text:
        return "No HTML files were found in the /syllabuses directory."

    return "\n".join(all_syllabus_text)