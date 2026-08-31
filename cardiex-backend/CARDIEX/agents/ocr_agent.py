import os
import io
import json
from typing import Dict, Any, List

try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "AIzaSyADjJYMI8QLQIaEPMpzpgwgdLwbZsXxDVc")

if GEMINI_AVAILABLE and GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

class OCRAgent:
    """
    Handles extracting structured data from medical documents and prescriptions via Gemini.
    """
    
    def extract_prescription(self, file_bytes: bytes, mime_type: str) -> List[Dict[str, Any]]:
        """
        Extracts medications from a prescription image/PDF.
        Returns a list of dicts with: name, dosage, frequency, time_of_intake
        """
        if not GEMINI_AVAILABLE:
            raise Exception("Gemini AI library is not installed.")
            
        model = genai.GenerativeModel("models/gemini-1.5-flash")
        
        prompt = (
            "You are a medical data extraction assistant. "
            "Read the attached prescription image/document and extract all medications. "
            "Return EXACTLY a JSON array of objects. Do not include markdown formatting or backticks. "
            "Each object must have these exact keys: 'name', 'dosage', 'frequency', 'time_of_intake'. "
            "If a value is not found, use 'Unknown'."
        )
        
        part = {"mime_type": mime_type, "data": file_bytes}
        
        try:
            response = model.generate_content([prompt, part])
            # Strip markdown if Gemini ignores instructions
            text = response.text.replace("```json", "").replace("```", "").strip()
            medications = json.loads(text)
            if not isinstance(medications, list):
                return []
            return medications
        except Exception as e:
            print(f"OCR Agent Prescription Error: {e}")
            return []

    def extract_medical_report(self, file_bytes: bytes, mime_type: str) -> Dict[str, Any]:
        """
        Extracts vitals, abnormalities, and summary from a medical report.
        Returns a dict: { extracted_data (dict), abnormalities (list), summary (str) }
        """
        if not GEMINI_AVAILABLE:
            raise Exception("Gemini AI library is not installed.")
            
        model = genai.GenerativeModel("models/gemini-1.5-flash")
        
        prompt = (
            "You are a medical report analyzer. Read the attached medical report. "
            "Return EXACTLY a JSON object. Do not include markdown formatting or backticks. "
            "The object must have these exact keys: "
            "1. 'extracted_data': a dictionary of key vital signs found (e.g. {'systolic_bp': 120, 'cholesterol': 200, 'heart_rate': 75}). Extract numbers wherever possible. "
            "2. 'abnormalities': an array of strings describing any abnormal findings (e.g. ['High cholesterol']). "
            "3. 'summary': a 1-2 sentence human-readable summary of the patient's condition based on the report. "
        )
        
        part = {"mime_type": mime_type, "data": file_bytes}
        
        try:
            response = model.generate_content([prompt, part])
            text = response.text.replace("```json", "").replace("```", "").strip()
            data = json.loads(text)
            return {
                "extracted_data": data.get("extracted_data", {}),
                "abnormalities": data.get("abnormalities", []),
                "summary": data.get("summary", "No summary could be generated.")
            }
        except Exception as e:
            print(f"OCR Agent Report Error: {e}")
            return {
                "extracted_data": {},
                "abnormalities": [f"Error extracting data: {str(e)}"],
                "summary": "Report analysis failed."
            }
