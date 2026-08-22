import os
from dotenv import load_dotenv
import streamlit as st

# Load variables from .env file
load_dotenv()

# ============================================================
# RESUME SCORING WEIGHTS
# ============================================================

TECH_WEIGHTS = {
    "similarity": 0.5,
    "skills": 0.3,
    "github": 0.2
}

NON_TECH_WEIGHTS = {
    "similarity": 0.7,
    "skills": 0.3
}


# ============================================================
# SKILL SET
# ============================================================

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


# ============================================================
# GEMINI API KEY
# ============================================================

def get_gemini_api_key():
    # 1. Streamlit secrets (optional)
    try:
        key = st.secrets.get("gemini_api_key")
        if key:
            return key
    except Exception:
        pass

    # 2. Environment variables (from .env or system)
    for var in ("GEMINI_API_KEY", "GOOGLE_API_KEY", "gemini_api_key"):
        key = os.getenv(var)
        if key:
            return key

    return None


GEMINI_API_KEY = get_gemini_api_key()
GEMINI_MODEL = "gemini-2.5-flash"