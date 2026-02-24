import re
import pdfplumber
from collections import Counter


def extract_pdf_text(filepath: str) -> str:
    """
    Extracts and returns all text content from a PDF resume file.

    Args:
        filepath: The absolute or relative path to the PDF file to read.

    Returns:
        A single string containing all extracted text from every page of the PDF.
        Returns an error message string if the file cannot be read.
    """
    try:
        text = ""
        with pdfplumber.open(filepath) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text.strip() if text else "No text could be extracted from the PDF."
    except FileNotFoundError:
        return f"Error: File not found at path '{filepath}'. Please provide a valid path."
    except Exception as e:
        return f"Error extracting PDF text: {str(e)}"


def extract_keywords(text: str, top_n: int = 40) -> str:
    """
    Extracts the most frequently occurring meaningful keywords from a block of text,
    filtering out common English stop words.

    Args:
        text: The input text to analyze (e.g., resume text or job description).
        top_n: The number of top keywords to return. Defaults to 40.

    Returns:
        A comma-separated string of the most relevant keywords found in the text.
    """
    stop_words = {
        'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
        'of', 'with', 'by', 'from', 'is', 'are', 'was', 'were', 'be', 'been',
        'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could',
        'should', 'may', 'might', 'shall', 'can', 'this', 'that', 'these',
        'those', 'i', 'we', 'you', 'he', 'she', 'it', 'they', 'my', 'our',
        'your', 'his', 'her', 'its', 'their', 'as', 'if', 'not', 'no', 'so',
        'up', 'out', 'about', 'into', 'over', 'after', 'also', 'than', 'then',
        'when', 'where', 'who', 'which', 'what', 'how', 'all', 'any', 'both',
        'each', 'few', 'more', 'most', 'other', 'some', 'such', 'only', 'own',
        'same', 'very', 'just', 'because', 'through', 'during', 'before', 'new',
        'used', 'using', 'use', 'work', 'worked', 'working', 'including', 'etc',
    }

    words = re.findall(r'\b[a-zA-Z][a-zA-Z+#.]{2,}\b', text.lower())
    filtered = [w for w in words if w not in stop_words]

    counter = Counter(filtered)
    top_keywords = [word for word, _ in counter.most_common(top_n)]

    return ", ".join(top_keywords)
