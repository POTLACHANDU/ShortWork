# file: smart_text_to_speech.py

import os
from gtts import gTTS

# Extra libraries for docx and pdf
from docx import Document
from PyPDF2 import PdfReader


def extract_text_from_file(filename: str) -> str:
    """
    Extract text from .txt, .docx, or .pdf files.
    """
    ext = os.path.splitext(filename)[1].lower()

    if ext == ".txt":
        with open(filename, "r", encoding="utf-8") as f:
            return f.read().strip()

    elif ext == ".docx":
        doc = Document(filename)
        return "\n".join([p.text for p in doc.paragraphs]).strip()

    elif ext == ".pdf":
        reader = PdfReader(filename)
        text = []
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text.append(page_text)
        return "\n".join(text).strip()

    else:
        raise ValueError(f"Unsupported file format: {ext}")


def file_to_speech(input_file: str, output_file: str, lang: str = "en", slow: bool = False) -> None:
    """
    Convert text from file to speech and save as audio.
    """
    try:
        text = extract_text_from_file(input_file)
    except Exception as e:
        print(f"Error extracting text: {e}")
        return

    if not text:
        print("Error: The file contains no readable text.")
        return

    try:
        obj = gTTS(text=text, lang=lang, slow=slow)
        obj.save(output_file)
        print(f"✅ Audio saved as '{output_file}'")
    except Exception as e:
        print(f"Error generating audio: {e}")


if __name__ == "__main__":
    input_filename = input("Enter the input file name (.txt, .docx, .pdf): ")
    output_filename = input("Enter audio file name (e.g., output.mp3): ")
    file_to_speech(input_filename, output_filename)
