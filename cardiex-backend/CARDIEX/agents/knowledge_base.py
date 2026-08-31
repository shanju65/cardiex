"""
Broadened Medical Knowledge Base for Cardiex RAG System.
Covers all health topics (not just cardiac) for comprehensive medical assistance.
Domain filter still blocks non-health topics (math, science, sports, etc.)
"""

MEDICAL_KNOWLEDGE_BASE = {
    "blood_pressure": {
        "normal": "Normal blood pressure is under 120/80 mmHg.",
        "elevated": "Elevated BP is 120-129/<80 mmHg. Lifestyle changes are recommended.",
        "hypertension_stage1": "Stage 1 Hypertension: 130-139/80-89 mmHg. Doctor consultation advised.",
        "hypertension_stage2": "Stage 2 Hypertension: 140+/90+ mmHg. Medication likely required.",
        "hypertensive_crisis": "Hypertensive Crisis: BP > 180/120 mmHg. EMERGENCY — seek care immediately."
    },
    "heart_rate": {
        "bradycardia": "Resting HR < 60 bpm may be bradycardia if symptomatic. Monitor closely.",
        "normal": "Normal resting heart rate: 60-100 bpm.",
        "elevated": "HR 100-120 bpm: May indicate anxiety, dehydration, or mild tachycardia.",
        "tachycardia": "HR > 120 bpm at rest: Tachycardia. Consult a physician promptly.",
        "critical": "HR > 150 bpm or < 40 bpm: CRITICAL. Seek emergency care immediately."
    },
    "cholesterol": {
        "optimal": "Total cholesterol < 200 mg/dL is optimal.",
        "borderline": "Total cholesterol 200-239 mg/dL is borderline high.",
        "high": "Total cholesterol >= 240 mg/dL is high. Lifestyle changes and medication may be needed.",
        "ldl_goal": "LDL < 100 mg/dL is optimal. LDL > 160 mg/dL is high risk.",
        "hdl": "HDL > 60 mg/dL is protective. HDL < 40 mg/dL increases risk."
    },
    "cardiac_risk_factors": {
        "smoking": "Smoking doubles the risk of heart disease and significantly raises stroke risk.",
        "diabetes": "Diabetes increases cardiac risk 2-4x. Blood glucose control is essential.",
        "obesity": "BMI > 30 (obese) significantly increases hypertension and cardiac risk.",
        "physical_inactivity": "Regular exercise (150 min/week) reduces cardiac risk by 35%.",
        "family_history": "Family history of premature heart disease is a major non-modifiable risk factor.",
        "age": "Men over 45 and women over 55 are at increased cardiac risk."
    },
    "lifestyle_recommendations": {
        "diet": "Follow a heart-healthy diet: DASH or Mediterranean. Low sodium (<2300mg/day), rich in fruits, vegetables, whole grains.",
        "exercise": "Aim for 150 minutes of moderate aerobic activity per week. Include strength training 2x/week.",
        "weight": "Maintain a healthy BMI (18.5-24.9). Even 5-10% weight reduction improves cardiac outcomes.",
        "smoking": "Quitting smoking reduces heart disease risk by 50% within 1 year.",
        "alcohol": "Limit alcohol to 1 drink/day for women, 2 for men. Excess raises BP and heart failure risk.",
        "stress": "Chronic stress elevates cortisol. Practice mindfulness, yoga, or relaxation techniques."
    },
    "symptoms": {
        "chest_pain": "Chest pain or pressure may indicate angina or heart attack. Seek emergency care immediately.",
        "shortness_of_breath": "Unexplained breathlessness, especially at rest or with mild exertion, may indicate cardiac disease.",
        "palpitations": "Irregular or rapid heartbeat. Can be benign but may indicate arrhythmia if persistent.",
        "dizziness": "Dizziness or fainting can be cardiac-related (arrhythmia, low BP). Evaluate if recurring.",
        "fatigue": "Unusual fatigue, especially in women, can be an early heart attack symptom.",
        "edema": "Leg swelling (edema) may indicate heart failure. Report to your doctor promptly.",
        "arm_pain": "Pain radiating to left arm or jaw is a classic heart attack warning sign. Call emergency services.",
        "sweating": "Cold sweats, especially with chest discomfort, can indicate a cardiac event.",
        "leg_pain": "Leg pain during walking (claudication) may indicate peripheral artery disease (PAD).",
        "back_pain": "Sudden severe back pain can indicate aortic dissection — a medical emergency.",
        "headache": "Severe sudden headache can be a sign of hypertensive emergency or stroke.",
        "vision_changes": "Sudden vision changes, especially with other symptoms, may indicate stroke or TIA."
    },
    "medications": {
        "beta_blockers": "Beta-blockers (e.g., metoprolol) slow heart rate and reduce workload on the heart.",
        "ace_inhibitors": "ACE inhibitors (e.g., lisinopril) lower blood pressure and reduce heart failure risk.",
        "statins": "Statins (e.g., atorvastatin) lower LDL cholesterol and reduce cardiac event risk.",
        "aspirin": "Low-dose aspirin helps prevent blood clots in high-risk patients. Consult doctor before starting.",
        "diuretics": "Diuretics reduce fluid retention and lower blood pressure.",
        "anticoagulants": "Blood thinners (e.g., warfarin, apixaban) prevent clots in atrial fibrillation patients."
    },
    "general_health": {
        "fever": "Fever > 38.3°C (101°F) may indicate infection. Persistent or high fever needs medical attention.",
        "diabetes": "Type 2 diabetes: fasting glucose > 126 mg/dL. Managed with diet, exercise, and medications.",
        "respiratory": "Chronic cough, wheezing, or shortness of breath may indicate asthma, COPD, or lung disease.",
        "skin": "Unusual moles, rashes, or skin changes should be evaluated by a dermatologist.",
        "bone_joint": "Joint pain, stiffness, or swelling may indicate arthritis. Bone pain can signal fractures or osteoporosis.",
        "digestive": "Persistent abdominal pain, nausea, or changes in bowel habits warrant medical evaluation.",
        "mental_health": "Anxiety and depression are common and treatable. They also increase cardiovascular risk significantly.",
        "sleep": "Poor sleep quality (< 7 hours) increases risk of hypertension, obesity, and heart disease.",
        "kidney": "Kidney disease can cause hypertension and is a major cardiac risk factor. Monitor creatinine levels.",
        "thyroid": "Thyroid disorders (hypo/hyperthyroidism) can affect heart rate and blood pressure."
    },
    "pain_by_location": {
        "leg_pain": "Leg pain can be from muscle strain, DVT (blood clots), PAD, or nerve compression. DVT is a medical emergency.",
        "chest_pain": "Chest pain requires urgent evaluation — can be cardiac, lung-related, or musculoskeletal.",
        "back_pain": "Back pain is usually musculoskeletal but can indicate kidney stones, infection, or aortic issues.",
        "abdominal_pain": "Abdominal pain causes range from indigestion to appendicitis, pancreatitis, or cardiac referred pain.",
        "head_pain": "Headaches can be tension, migraine, cluster, or from hypertension or stroke.",
        "arm_pain": "Arm pain that is left-sided and radiates to jaw/chest is a cardiac emergency sign.",
        "jaw_pain": "Jaw pain combined with chest discomfort is a warning sign of cardiac event."
    }
}

# Broad health domain keywords — covers all medical topics
HEALTH_DOMAIN_KEYWORDS = [
    # Body parts and systems
    "heart", "cardiac", "cardio", "chest", "lung", "kidney", "liver", "brain", "skin", "bone",
    "joint", "muscle", "nerve", "eye", "ear", "throat", "stomach", "bowel", "bladder",
    "leg", "arm", "back", "neck", "head", "shoulder", "knee", "hip", "foot", "hand",
    # Vitals and measurements
    "blood pressure", "bp", "heart rate", "pulse", "temperature", "glucose", "sugar",
    "cholesterol", "bmi", "weight", "oxygen", "spo2", "saturation",
    # Conditions and diseases
    "hypertension", "diabetes", "obesity", "cancer", "stroke", "asthma", "copd",
    "arthritis", "osteoporosis", "anemia", "thyroid", "depression", "anxiety",
    "heart attack", "myocardial", "infarction", "angina", "heart failure", "arrhythmia",
    "atrial fibrillation", "tachycardia", "bradycardia", "atherosclerosis",
    "infection", "fever", "flu", "pneumonia", "bronchitis", "sinusitis", "allergy",
    "eczema", "psoriasis", "rash", "acne", "dermatitis",
    "kidney disease", "renal", "dialysis", "liver disease", "hepatitis", "cirrhosis",
    "sleep apnea", "insomnia", "migraine", "epilepsy", "alzheimer", "parkinson",
    "colon", "appendix", "ulcer", "acid reflux", "gerd", "ibs", "crohn",
    "dvt", "clot", "embolism", "pad", "peripheral artery",
    # Symptoms (universal health)
    "pain", "ache", "hurt", "sore", "swelling", "swollen", "rash", "itch", "fatigue",
    "tired", "weak", "dizzy", "nausea", "vomit", "diarrhea", "constipation",
    "breathless", "shortness of breath", "cough", "sneeze", "congestion",
    "bleed", "bruise", "numbness", "tingling", "cramp", "stiff",
    "chest pain", "leg pain", "back pain", "headache", "jaw pain", "arm pain",
    "sweating", "chills", "shiver", "faint", "pass out", "unconscious",
    "palpitation", "irregular heartbeat", "sweat",
    # Treatments and care
    "medication", "medicine", "drug", "pill", "tablet", "injection", "vaccine",
    "surgery", "operation", "therapy", "treatment", "diagnosis", "test",
    "blood test", "ecg", "ekg", "mri", "scan", "xray", "ultrasound",
    "doctor", "hospital", "clinic", "emergency", "ambulance",
    "statin", "aspirin", "beta blocker", "ace inhibitor", "antibiotic",
    "lisinopril", "metoprolol", "atorvastatin", "warfarin", "insulin",
    # Lifestyle and wellness
    "diet", "exercise", "sleep", "stress", "smoking", "alcohol", "nutrition",
    "vitamin", "supplement", "fitness", "wellness", "health", "healthy",
    "weight loss", "weight gain", "bmi", "calories", "hydration", "water",
    # Personal health data
    "my health", "my heart", "my bp", "my pressure", "my risk", "my weight",
    "my medication", "my symptom", "my pain", "i feel", "i have", "i am feeling",
    "my doctor", "should i", "is it normal", "what does", "how do i",
    # General health questions
    "symptom", "condition", "disease", "illness", "sick", "unwell", "monitor",
    "assessment", "vital", "metric", "risk factor", "prevention", "cause"
]

# Hard non-health topics to ALWAYS reject
NON_HEALTH_TOPIC_INDICATORS = [
    "math", "calculus", "algebra", "geometry", "physics", "chemistry",
    "programming", "code", "software", "python", "javascript", "computer",
    "history", "geography", "politics", "economics", "finance", "stock",
    "sports", "football", "cricket", "chess", "game", "movie", "music",
    "recipe", "cooking", "travel", "tourism", "weather", "news",
    "what is 2", "what is 3", "what is 4", "what is 5", "what is 6",
    "what is 7", "what is 8", "what is 9", "calculate", "solve", "equation"
]
