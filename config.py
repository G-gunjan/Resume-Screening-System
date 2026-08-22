import os
from dotenv import load_dotenv
import streamlit as st

TECH_WEIGHTS = {
    "similarity": 0.5,
    "skills": 0.3,
    "github": 0.2
}

NON_TECH_WEIGHTS = {
    "similarity": 0.7,
    "skills": 0.3
}

SKILL_SET = [
    "python",
    "java",
    "machine learning",
    "deep learning",
    "nlp",
    "sql",
    "data analysis",
    "tensorflow",
    "pytorch",
    "excel",
    "communication",
    "aws",
    "docker",
    "kubernetes"
]


load_dotenv()

def get_gemini_api_key():
   
    try:
        # Try both possible ways
        if "gemini_api_key" in st.secrets:
            key = st.secrets["gemini_api_key"]
            if key and str(key).strip():
                return str(key).strip()
    except Exception:
        pass

    for var in ["GEMINI_API_KEY", "GOOGLE_API_KEY", "gemini_api_key"]:
        key = os.getenv(var)
        if key and key.strip():
            return key.strip()

    return None


GEMINI_API_KEY = get_gemini_api_key()
GEMINI_MODEL = "gemini-2.5-flash"