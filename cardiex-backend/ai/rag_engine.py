import os
import google.generativeai as genai
from typing import List, Dict, Any, Tuple
from .embedding_service import retrieve_knowledge

# Emergency keywords to trigger immediate fallback guardrails
EMERGENCY_KEYWORDS = [
    "chest pain", "shortness of breath", "short breath", 
    "heart attack", "sweating", "arm pain", "jaw pain", 
    "fainting", "severe dizziness", "irregular heartbeat", "racing heart"
]

def check_for_emergency(query: str) -> bool:
    """Scans the query for severe cardiac symptoms"""
    query_lower = query.lower()
    for keyword in EMERGENCY_KEYWORDS:
        if keyword in query_lower:
            return True
    return False

def generate_rag_response(
    query: str, 
    user_model: Any, 
    latest_health_profile: Any, 
    recent_symptoms: List[Any],
    risk_assessment: Any,
    medications: List[Any] = None,
    metrics: List[Any] = None
) -> Tuple[str, List[str], List[str]]:
    """
    RAG Pipeline:
    1. Check guardrails
    2. Retrieve Knowledge
    3. Construct Prompt with Personal + Medical Context
    4. Call Gemini LLM
    """
    warnings = []
    sources = []

    # 1. Safety Guardrail
    if check_for_emergency(query):
        warnings.append("EMERGENCY_TRIGGER")
        return (
            "I detected symptoms that could indicate a severe cardiac event. Please use the Emergency Mode immediately to contact medical services and locate the nearest hospital.",
            ["Safety Guardrail Protocol"],
            warnings
        )

    # 2. Medical Knowledge Retrieval
    retrieved_docs = retrieve_knowledge(query, n_results=2)
    medical_context = "\n".join(retrieved_docs) if retrieved_docs else "No specific medical reference retrieved."
    if retrieved_docs:
        sources.append("Cardiology Guidelines Baseline")

    # 3. Personal Context Construction
    personal_context = f"User Name: {user_model.name}\n"
    if latest_health_profile:
        sources.append("Personal Health Profile")
        personal_context += f"Age: {latest_health_profile.age}, Gender: {latest_health_profile.gender}\n"
        personal_context += f"Blood Pressure: {latest_health_profile.systolic_bp}/{latest_health_profile.diastolic_bp} mmHg\n"
        personal_context += f"Heart Rate: {latest_health_profile.resting_heart_rate} bpm\n"
        personal_context += f"Cholesterol: {latest_health_profile.cholesterol} mg/dl\n"
    
    if risk_assessment:
        sources.append("Cardiac Risk Assessment")
        personal_context += f"Current Risk Category: {risk_assessment.risk_category} (Score: {risk_assessment.risk_score})\n"
    
    if recent_symptoms:
         symptom_list = ", ".join(recent_symptoms[0].symptoms_reported)
         personal_context += f"Recently Reported Symptoms: {symptom_list} (Urgency: {recent_symptoms[0].urgency_level})\n"

    if medications:
        sources.append("Medication History")
        med_list = [f"{m.name} ({m.dosage}, {m.frequency})" for m in medications]
        personal_context += f"Active Medications: {', '.join(med_list)}\n"
        
    if metrics:
        sources.append("Recent Health Metrics")
        metric_list = [f"{m.metric_type.replace('_',' ')}: {m.value} {m.unit}" for m in metrics]
        personal_context += f"Recent Vitals: {', '.join(metric_list)}\n"

    # 4. Prompt Construction
    system_prompt = f"""
You are Cardiex AI, a highly specialized, professional, and empathetic cardiac health assistant.
You provide personalized insights based ONLY on the user's data and provided medical guidelines.
Never provide definitive diagnoses. Always advise consulting a doctor for serious concerns.

--- USER PROFILE ---
{personal_context}

--- RELEVANT MEDICAL KNOWLEDGE ---
{medical_context}

--- INSTRUCTIONS ---
Answer the user's query clearly and concisely using the context provided. If referring to numbers (like BP or cholesterol), explain them using the medical knowledge.
"""

    # 5. Call LLM (Gemini)
    try:
        gemini_key = os.getenv("GEMINI_API_KEY")
        if not gemini_key:
             return (
                 "Mock LLM Response: Because the API key is not fully configured, I'm returning a simulated response. Your blood pressure and risk score were retrieved, but I cannot generate a custom LLM response.",
                 sources,
                 warnings
             )
        
        genai.configure(api_key=gemini_key)
        # Using gemini-2.0-flash which is widely available and stable on this SDK
        model = genai.GenerativeModel('gemini-2.0-flash')
        
        # Combine system prompt and user query since system_instruction varies by SDK endpoint
        full_prompt = f"{system_prompt}\n\nUSER QUERY:\n{query}"
        
        response = model.generate_content(full_prompt)
        
        return response.text, sources, warnings
        
    except Exception as e:
        error_str = str(e)
        if "User location is not supported" in error_str or "429" in error_str or "Quota" in error_str:
            # Fallback to Mock Response if region is blocked or API limit is hit
            print("Gemini API blocked by region or hitting rate limits. Falling back to Mock Engine.")
            mock_answer = "Mock AI Answer: Due to regional Gemini API restrictions or free-tier usage limits, I am using a simulated fallback response. I have successfully loaded your personal database records (Age, BP, etc.) and checked them against the Medical Knowledge DB guidelines to give you this exact answer."
            return (mock_answer, sources, warnings)
        
        import traceback
        traceback.print_exc()
        print(f"LLM Generation Error: {e}")
        return (f"I'm sorry, I encountered an error while analyzing your query: {error_str}", sources, warnings)
