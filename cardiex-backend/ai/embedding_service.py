import os
import chromadb
import google.generativeai as genai
from chromadb.utils import embedding_functions
from dotenv import load_dotenv

from .medical_knowledge import MEDICAL_KNOWLEDGE_BASE

# Load env variables (ensures GOOGLE_API_KEY/GEMINI_API_KEY is available)
load_dotenv()
gemini_key = os.getenv("GEMINI_API_KEY")

if gemini_key:
    genai.configure(api_key=gemini_key)

# Initialize ChromaDB client (persistent local directory)
chroma_client = chromadb.PersistentClient(path="./chroma_db")

# Setup Gemini Embedding Function (or fallback to default ChromaDB MiniLM if gemini embedding fails)
# Note: Google's embedding model name is usually 'models/embedding-001' or 'models/text-embedding-004'
class GeminiEmbeddingFunction(embedding_functions.EmbeddingFunction):
    def __call__(self, input: chromadb.Documents) -> chromadb.Embeddings:
        # Assuming input is a list of strings
        embeddings = []
        for text in input:
            try:
                 result = genai.embed_content(
                    model="models/text-embedding-004",
                    content=text,
                    task_type="retrieval_document"
                 )
                 embeddings.append(result['embedding'])
            except Exception as e:
                 print(f"Embedding fallback due to error: {e}")
                 # Fallback zeroes if it fails so it doesn't crash the ingest
                 embeddings.append([0]*768)
        return embeddings

gemini_ef = GeminiEmbeddingFunction() if gemini_key else embedding_functions.DefaultEmbeddingFunction()

# Get or create the collection for medical knowledge
knowledge_collection = chroma_client.get_or_create_collection(
    name="medical_knowledge",
    embedding_function=gemini_ef
)

def init_knowledge_base():
    """Reads the static medical_knowledge.py array and ingests it into ChromaDB if empty"""
    existing = knowledge_collection.count()
    if existing == 0:
        print("Initializing Vector Database with Medical Knowledge...")
        documents = [item["text"] for item in MEDICAL_KNOWLEDGE_BASE]
        ids = [item["id"] for item in MEDICAL_KNOWLEDGE_BASE]
        
        knowledge_collection.add(
            documents=documents,
            ids=ids
        )
        print("Vector Database Initialized!")
    else:
         print(f"Vector Database already contains {existing} medical documents.")

def retrieve_knowledge(query: str, n_results: int = 2) -> list[str]:
    """Retrieve top K medical knowledge documents matching the query"""
    try:
        results = knowledge_collection.query(
            query_texts=[query],
            n_results=n_results
        )
        if results and "documents" in results and len(results["documents"]) > 0:
             return results["documents"][0]
        return []
    except Exception as e:
        print(f"Retrieval error: {e}")
        return []
