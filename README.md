# 🚀 IntelliHire – AI-Powered Resume Screening & Candidate Ranking System

<p align="center">
  <b>An Intelligent Recruitment Solution Powered by NLP, BERT, and GitHub Analytics</b>
</p>

## 📌 Overview

**IntelliHire** is an AI-powered resume screening and candidate ranking system designed to automate the recruitment process. It uses Natural Language Processing (NLP), BERT-based semantic similarity, skill extraction, and GitHub profile analytics to evaluate and rank candidates based on their suitability for a given job description.

Unlike traditional keyword-based resume screening systems, IntelliHire understands contextual relationships between job descriptions and resumes, helping recruiters identify relevant candidates more efficiently.

## ✨ Key Features

- **Automated Resume Parsing:** Extracts text from PDF and DOCX resumes.
- **Semantic Similarity:** Uses BERT embeddings to measure contextual similarity between resumes and job descriptions.
- **Intelligent Skill Extraction:** Uses spaCy PhraseMatcher to identify matched and missing skills.
- **GitHub Profile Analysis:** Evaluates practical development experience using followers, repository stars, forks, language diversity, and recent activity.
- **Candidate Ranking:** Generates a weighted final score to rank candidates.
- **Skill Gap Analysis:** Identifies missing skills and areas for improvement.
- **Personalized Feedback:** Provides recommendations based on candidate evaluation.
- **Data Visualization:** Displays candidate rankings and metric-wise comparison charts.

## 🧠 Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend / Dashboard | Streamlit |
| NLP | spaCy |
| Deep Learning | BERT, PyTorch |
| Semantic Matching | BERT Embeddings, Cosine Similarity |
| Skill Extraction | spaCy PhraseMatcher |
| Resume Processing | pdfplumber, python-docx |
| Data Visualization | Plotly |
| External Integration | GitHub API |

## ⚙️ System Architecture

The system follows a structured pipeline:

1. Job Description Input
2. Resume Upload (PDF/DOCX)
3. Text Extraction
4. Text Preprocessing
5. Skill Extraction
6. BERT Embedding Generation
7. Semantic Similarity Calculation
8. GitHub Profile Analysis
9. Final Score Computation
10. Candidate Ranking and Feedback Generation

## 📊 Candidate Scoring Mechanism

IntelliHire evaluates candidates using three major parameters:

| Evaluation Parameter | Weightage |
|---|---:|
| Semantic Similarity Score | 60% |
| Skill Match Score | 30% |
| GitHub Performance Score | 10% |

### Final Score Formula

```python
Final Score = (0.6 * Similarity Score) + \
              (0.3 * Skill Score) + \
              (0.1 * GitHub Score)
```

**1. Semantic Similarity (60%)**

BERT generates contextual embeddings for resumes and job descriptions. Cosine similarity measures how closely the two documents match semantically.

**2. Skill Match (30%)**

Skills are extracted using spaCy PhraseMatcher and compared against the required skills in the job description.

```python
Skill Score = Matched Skills / Total Required Skills
```

**3. GitHub Performance (10%)**

GitHub analysis considers:
- Profile followers
- Repository stars and forks
- Programming language diversity
- Recent repository activity

## 🔄 Feedback Generation

The system generates candidate-specific recommendations:

| Evaluation Result | Recommendation |
|---|---|
| Low semantic similarity | Improve resume relevance |
| Missing required skills | Learn the identified skills |
| Low GitHub performance | Improve project portfolio |

## 🖥️ Application Workflow

The application accepts a job description, multiple resumes, and optional GitHub profile links. It processes the information, calculates individual evaluation scores, and presents candidates in ranked order.

## 📂 Project Structure

```text
IntelliHire/
│
├── app.py
├── requirements.txt
├── README.md
│
├── models/
│   └── bert_model/
│
├── utils/
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   ├── similarity.py
│   └── github_analyzer.py
│
└── assets/
    └── screenshots/
```

*Note: This is a suggested organizational structure. Adjust it according to your actual repository.*

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/G-gunjan/Resume-Screening-System.git
```

### 2. Navigate to the Project Directory

```bash
cd Resume-Screening-System
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**Linux / macOS**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
streamlit run app.py
```

Open the local URL provided by Streamlit in your browser.

## 🎯 Applications

- Recruitment and talent acquisition
- Automated resume shortlisting
- Job-candidate matching
- Technical recruitment
- Candidate skill gap identification
- Placement and career assessment systems

## ⚠️ Limitations

- Limited predefined skill set.
- GitHub evaluation depends on profile availability.
- BERT has relatively high computational requirements.
- GitHub activity alone cannot fully represent a candidate's abilities.

## 🔮 Future Enhancements

- Multilingual resume screening.
- LinkedIn profile integration.
- Dynamic skill extraction.
- Explainable AI for transparent candidate evaluation.
- Improved scalability and performance.


## 📜 License

This project is licensed under the MIT License.

---

<p align="center">
  ⭐ If you find IntelliHire interesting, consider giving this repository a star!
</p>
