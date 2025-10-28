import pdfplumber
import os

def parse_pdf(file_path):
    """
    Extract text from a PDF file.
    """
    if not os.path.exists(file_path):
        print(f"[Error] File does not exist: {file_path}")
        return ""

    text = ""
    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"[Error] Failed to parse PDF: {e}")
    
    return text.strip()

def parse_text_file(file_path):
    """
    Extract text from a plain text file.
    """
    if not os.path.exists(file_path):
        print(f"[Error] File does not exist: {file_path}")
        return ""

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()
    except Exception as e:
        print(f"[Error] Failed to read text file: {e}")
        return ""

    return text.strip()

def combine_rules_and_sops(manual_rules: str, sop_text: str):
    """
    Combine manual rules and SOP text into a single string.
    This will be sent to DeepSeek along with website content.
    """
    combined = "Rules and Regulations:\n"
    if manual_rules:
        combined += manual_rules.strip() + "\n\n"
    if sop_text:
        combined += "SOP Content:\n" + sop_text.strip()
    return combined
