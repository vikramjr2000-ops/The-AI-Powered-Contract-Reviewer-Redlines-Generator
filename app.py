from http import client
from importlib.resources import path
import os
import openai
import pdfplumber

# Initialize the openai API client
openai.api_key = os.getenv("OPENAI_API_KEY")

file_path = "C:/Users/contract/ai_contract_review_report.pdf"

with pdfplumber.open(file_path) as pdf:
    text = ""
    for page in pdf.pages:
        text += page.extract_text() or ""

print("=*90")
print("AI POWERED CONTRACT REVIEWER")
print("=*90")

print("\n Contract: mutual NDA ")
print("\n Extracted CONTRACT TEXT:\n")
print(text)
