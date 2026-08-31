import os
from typing import Dict, Any, List
from .knowledge_base import MEDICAL_KNOWLEDGE_BASE, HEALTH_DOMAIN_KEYWORDS, NON_HEALTH_TOPIC_INDICATORS

try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

# ─── Gemini Configuration ───────────────────────────────────────────────────
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "AIzaSyADjJYMI8QLQIaEPMpzpgwgdLwbZsXxDVc")

if GEMINI_AVAILABLE and GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)


class LLMAgent:
    """
    Gemini-powered RAG-based Health AI Agent for Cardiex.

    Pipeline:
    1. Receive query
    2. Domain Filter  →  reject non-health queries
    3. Emergency Guardrail  →  override if dangerous symptoms
    4. Retrieve user context from DB (passed in as dict)
    5. Retrieve relevant medical knowledge from knowledge base
    6. Build structured RAG prompt
    7. Call Gemini API
    8. Return structured response
    """

    EMERGENCY_KEYWORDS = [
        "chest pain", "heart attack", "can't breathe", "cannot breathe",
        "short of breath", "shortness of breath", "arm pain", "jaw pain",
        "fainting", "passed out", "sweating profusely", "cold sweat",
        "sweating and chest", "severe chest", "crushing pain"
    ]

    SYSTEM_PROMPT = """You are Cardiex AI — a helpful, empathetic health assistant specializing in cardiac health and general personal wellbeing.

RULES YOU MUST FOLLOW:
1. You ONLY answer health, medical, and personal wellbeing questions.
2. If asked about math, science, politics, sports, history, programming, recipes, travel, or any non-health topic — respond EXACTLY: "I can only answer health and medical-related questions. Please ask me about your symptoms, medications, heart health, or personal wellbeing."
3. Use the patient context and medical knowledge provided to give personalized answers.
4. If symptoms suggest a possible emergency (chest pain, severe shortness of breath, stroke symptoms), immediately recommend seeking emergency care.
5. Always remind users to consult their doctor for formal medical advice.
6. Be compassionate, clear, and avoid overly technical jargon.
7. Structure your responses clearly with bullet points or numbered steps when listing information.
8. Keep responses concise but complete — aim for 3-6 sentences for simple questions, more for complex ones.

SCOPE: You can answer about heart health, blood pressure, cholesterol, medications, leg pain, back pain, skin conditions, diabetes, respiratory issues, mental health, sleep, nutrition, exercise, cancer screening, and any other personal health topic."""

    def _is_health_domain(self, query: str) -> bool:
        """Step 2: Domain filter — allows health, blocks non-health."""
        q_lower = query.lower()

        # Hard block: explicit non-health indicators
        if any(kw in q_lower for kw in NON_HEALTH_TOPIC_INDICATORS):
            # Even if it also contains health words, check ratio
            non_health_count = sum(1 for kw in NON_HEALTH_TOPIC_INDICATORS if kw in q_lower)
            health_count = sum(1 for kw in HEALTH_DOMAIN_KEYWORDS if kw in q_lower)
            if non_health_count > health_count:
                return False

        # Allow if any health keyword present
        if any(kw in q_lower for kw in HEALTH_DOMAIN_KEYWORDS):
            return True

        # Short queries that are clearly personal health intent
        health_intent_phrases = [
            "i feel", "i have", "i am", "my body", "should i", "is it normal",
            "tell me about", "what is", "how do i", "how to", "can i", "why do i",
            "what causes", "what are the symptoms"
        ]
        if any(q_lower.startswith(p) or p in q_lower for p in health_intent_phrases):
            return True

        return False

    def _is_emergency(self, query: str) -> bool:
        """Step 3: Emergency guardrail."""
        q_lower = query.lower()
        return any(kw in q_lower for kw in self.EMERGENCY_KEYWORDS)

    def _format_user_context(self, context: Dict[str, Any]) -> str:
        """Step 4: Format patient's health data for injection into prompt."""
        parts = ["=== PATIENT HEALTH DATA ==="]

        risk = context.get("risk_summary", {})
        if risk:
            parts.append(f"Cardiac Risk: {risk.get('level', 'Unknown')} (Score: {risk.get('score', 'N/A')})")

        profile = context.get("health_profile", {})
        if profile:
            parts.append(f"Profile: Age {profile.get('age', '?')}, Gender: {profile.get('gender', '?')}, Smoker: {profile.get('smoker', False)}, Diabetic: {profile.get('diabetes', False)}")

        vitals = context.get("health_summary", {})
        if vitals:
            bp = f"{vitals.get('systolic_bp', '?')}/{vitals.get('diastolic_bp', '?')}" if vitals.get('systolic_bp') else "Not logged"
            hr = f"{vitals.get('heart_rate', '?')} bpm" if vitals.get('heart_rate') else "Not logged"
            weight = f"{vitals.get('weight', '?')} kg" if vitals.get('weight') else "Not logged"
            parts.append(f"Latest Vitals — BP: {bp} mmHg | HR: {hr} | Weight: {weight}")

        medications = context.get("medications", [])
        if medications:
            med_names = ", ".join([m.get("name", "Unknown") for m in medications])
            parts.append(f"Current Medications: {med_names}")

        if len(parts) == 1:
            parts.append("No health data logged yet.")

        return "\n".join(parts)

    def _retrieve_medical_knowledge(self, query: str) -> str:
        """Step 5: Retrieve relevant snippets from the knowledge base."""
        q_lower = query.lower()
        retrieved = {}

        kb_map = {
            ("blood pressure", "bp", "hypertension", "systolic", "diastolic"): "blood_pressure",
            ("heart rate", "pulse", "hr", "tachycardia", "bradycardia", "bpm"): "heart_rate",
            ("cholesterol", "ldl", "hdl", "lipid", "statin"): "cholesterol",
            ("risk", "risk factor", "smoking", "diabetes", "obese", "bmi", "family history"): "cardiac_risk_factors",
            ("diet", "exercise", "lifestyle", "smoking", "weight", "alcohol", "stress", "sleep", "fitness"): "lifestyle_recommendations",
            ("symptom", "feel", "pain", "breathe", "dizzy", "fatigue", "swell", "sweat", "chest", "leg", "arm"): "symptoms",
            ("medication", "medicine", "drug", "pill", "statin", "aspirin", "lisinopril"): "medications",
            ("fever", "skin", "rash", "bone", "joint", "digestive", "kidney", "thyroid", "mental", "anxiety", "depression"): "general_health",
            ("leg pain", "back pain", "head pain", "chest pain", "arm pain", "abdominal"): "pain_by_location"
        }

        for keywords, kb_key in kb_map.items():
            if any(kw in q_lower for kw in keywords):
                retrieved[kb_key] = MEDICAL_KNOWLEDGE_BASE.get(kb_key, {})

        if not retrieved:
            retrieved["general_health"] = MEDICAL_KNOWLEDGE_BASE.get("general_health", {})

        # Flatten to text
        lines = ["=== MEDICAL KNOWLEDGE BASE ==="]
        for section, content in retrieved.items():
            lines.append(f"\n[{section.replace('_', ' ').upper()}]")
            if isinstance(content, dict):
                for k, v in list(content.items())[:5]:
                    lines.append(f"• {v}")

        return "\n".join(lines)

    def _call_gemini(self, prompt: str) -> str:
        """Step 7: Call Gemini API with the full RAG prompt."""
        if not GEMINI_AVAILABLE:
            return "Gemini AI library not installed. Please run: pip install google-generativeai"

        # Try models in order of preference
        model_names = ["models/gemini-2.5-flash", "models/gemini-1.5-flash", "models/gemini-1.5-pro"]

        for model_name in model_names:
            try:
                model = genai.GenerativeModel(
                    model_name=model_name,
                    system_instruction=self.SYSTEM_PROMPT
                )
                response = model.generate_content(prompt)
                return response.text
            except Exception as e:
                err_str = str(e).lower()
                if "quota" in err_str or "rate" in err_str or "429" in err_str:
                    # Try next model
                    continue
                elif "not found" in err_str or "not supported" in err_str:
                    continue
                else:
                    return f"I encountered an error reaching the AI service: {str(e)}"

        # All models failed — provide a helpful knowledge-based response
        return (
            "I'm currently experiencing high demand and the AI service is temporarily unavailable. "
            "Based on your health profile and the medical knowledge base, here are some general guidelines:\n\n"
            "• Monitor your blood pressure regularly (target: under 120/80 mmHg)\n"
            "• Keep track of your heart rate (normal resting: 60-100 bpm)\n"
            "• Maintain a heart-healthy diet and regular exercise (150 min/week)\n"
            "• If you have urgent symptoms, please use the Symptom Checker or contact your doctor.\n\n"
            "Please try again in a moment when the AI service is available."
        )


    def process_query(self, query: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Full RAG Pipeline — entry point.
        """

        # ── STEP 2: DOMAIN FILTER ──────────────────────────────────────
        if not self._is_health_domain(query):
            return {
                "answer": "I can only answer health and medical-related questions. Please ask me about your symptoms, medications, heart health, or personal wellbeing.",
                "sources": [],
                "warning": None,
                "requires_triage": False,
                "domain_rejected": True
            }

        # ── STEP 3: EMERGENCY GUARDRAIL ───────────────────────────────
        if self._is_emergency(query):
            return {
                "answer": "⚠️ I detected potentially serious symptoms in your message. Please do NOT rely on an AI chatbot for emergencies.\n\n**Call emergency services immediately (112 / 911) or have someone drive you to the nearest hospital.** If you're unsure, use the Symptom Checker to get a triage assessment.",
                "sources": ["Emergency Guardrail"],
                "warning": "EMERGENCY_OVERRIDE",
                "requires_triage": True,
                "domain_rejected": False
            }

        # ── STEP 4: RETRIEVE USER CONTEXT ─────────────────────────────
        user_context_str = self._format_user_context(context)

        # ── STEP 5: RETRIEVE MEDICAL KNOWLEDGE ─────────────────────────
        knowledge_str = self._retrieve_medical_knowledge(query)

        # ── STEP 6: BUILD RAG PROMPT ────────────────────────────────────
        full_prompt = f"""{user_context_str}

{knowledge_str}

=== PATIENT QUESTION ===
{query}

Please answer the patient's question using their health data and the medical knowledge provided. Be helpful, empathetic, and concise."""

        # ── STEP 7: CALL GEMINI ─────────────────────────────────────────
        answer = self._call_gemini(full_prompt)

        # ── STEP 8: BUILD RESPONSE ──────────────────────────────────────
        sources = []
        if "PATIENT HEALTH DATA" in user_context_str and "Not logged" not in user_context_str:
            sources.append("user_health_data")
        sources.append("medical_knowledge_base")
        sources.append("Gemini 2.0 Flash")

        return {
            "answer": answer,
            "sources": sources,
            "warning": None,
            "requires_triage": False,
            "domain_rejected": False
        }
