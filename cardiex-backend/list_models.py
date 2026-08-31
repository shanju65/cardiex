import os
import google.generativeai as genai
import warnings

warnings.filterwarnings('ignore')

try:
    from dotenv import load_dotenv
    load_dotenv()
    genai.configure(api_key=os.getenv('GEMINI_API_KEY'))
    models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
    with open('model_output.txt', 'w') as f:
        f.write(','.join(models))
except Exception as e:
    with open('model_output.txt', 'w') as f:
        f.write(str(e))
