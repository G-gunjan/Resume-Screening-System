# 🚀 IntelliHire – AI-Powered Resume Screening & Candidate Ranking System

<p align="center">
  <b>An Intelligent Recruitment Solution Powered by NLP, BERT, and GitHub Analytics</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?logo=python" />
  <img src="https://img.shields.io/badge/Framework-Streamlit-red?logo=streamlit" />
  <img src="https://img.shields.io/badge/AI-BERT-purple" />
  <img src="https://img.shields.io/badge/NLP-spaCy-green" />
  <img src="https://img.shields.io/badge/Deep%20Learning-PyTorch-orange?logo=pytorch" />
</p>

---
## Demo
https://www.youtube.com/watch?v=y_ilMZPYFio
---

## 📌 Overview

**IntelliHire** is an AI-powered resume screening and candidate ranking system designed to automate and improve the recruitment process.

The system leverages Natural Language Processing (NLP), BERT-based semantic similarity, intelligent skill extraction, and GitHub profile analytics to evaluate candidates against specific job descriptions.

Unlike traditional keyword-based resume screening systems, IntelliHire uses contextual understanding to identify relevant candidates, evaluate their technical skills, and assess their practical development experience.

The system generates a comprehensive candidate ranking score by combining three evaluation parameters:

- Semantic Similarity – 60%
- Skill Matching – 30%
- GitHub Performance – 10%

It also identifies skill gaps and generates personalized feedback to help candidates improve their profiles.

## ✨ Key Features

- 📄 **Automated Resume Parsing:** Extracts text from PDF and DOCX resumes.
- 🧠 **BERT-Based Semantic Matching:** Understands contextual relationships between job descriptions and resumes.
- 🔍 **Intelligent Skill Extraction:** Identifies matched and missing skills using spaCy PhraseMatcher.
- 🐙 **GitHub Profile Analysis:** Evaluates practical development experience using GitHub metrics.
- 📊 **Candidate Ranking:** Generates weighted scores and ranks candidates automatically.
- 🎯 **Skill Gap Analysis:** Highlights missing technical skills.
- 💡 **Personalized Feedback:** Provides recommendations based on candidate evaluation.
- 📈 **Data Visualization:** Displays candidate rankings and metric-wise comparisons through interactive charts.
- 👨‍💻 **Recruiter Dashboard:** Provides an interface for reviewing candidate evaluation results.

## 🧠 Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend / Dashboard | Streamlit |
| Natural Language Processing | spaCy |
| Deep Learning | BERT, PyTorch |
| Semantic Matching | BERT Embeddings, Cosine Similarity |
| Skill Extraction | spaCy PhraseMatcher |
| Resume Processing | pdfplumber, python-docx |
| Data Visualization | Plotly |
| External Integration | GitHub API |

---

## 🏗️ System Architecture

IntelliHire follows a modular architecture that processes resumes, extracts relevant features, evaluates candidates, and generates a final ranking.

### 1. Overall System Architecture

```mermaid
flowchart TD
    A(["START"]) --> B["Job Description Input"]
    A --> C["Upload Resumes (PDF/DOCX)"]
    A --> D["GitHub Profile Links (Optional)"]

    B --> E["Text Preprocessing"]
    C --> F["Resume Text Extraction"]
    F --> E

    E --> G["Feature Extraction"]

    G --> H["Skill Extraction<br/>spaCy PhraseMatcher"]
    G --> I["BERT Embedding Generation"]

    H --> J["Skill Match Score"]
    I --> K["Semantic Similarity Score"]

    J --> L["Final Score Engine"]
    K --> L

    D --> M["GitHub Profile Analysis"]
    M --> N["GitHub Performance Score"]

    L --> O["Weighted Score Computation"]
    N --> O

    O --> P["Candidate Ranking"]
    P --> Q["Skill Gap Analysis"]
    Q --> R["Personalized Feedback"]
    R --> S["Streamlit Dashboard"]

    S --> T(["END"])

    classDef input fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef process fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
    classDef scoring fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef output fill:#ffedd5,stroke:#ea580c,color:#9a3412

    class B,C,D input
    class E,F,G,H,I,M process
    class J,K,L,N,O scoring
    class P,Q,R,S output
```

### 2. Candidate Scoring Architecture

The final candidate score is calculated using three weighted evaluation parameters.

```mermaid
flowchart LR
    A["Semantic Similarity"] -->|"60%"| D["Final Score Engine"]
    B["Skill Matching"] -->|"30%"| D
    C["GitHub Analysis"] -->|"10%"| D

    D --> E["Candidate Ranking"]
    E --> F["Personalized Feedback"]

    style A fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    style B fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
    style C fill:#ffedd5,stroke:#ea580c,color:#9a3412
    style D fill:#dcfce7,stroke:#16a34a,color:#14532d
    style E fill:#fef3c7,stroke:#d97706,color:#92400e
    style F fill:#fce7f3,stroke:#db2777,color:#831843
```

---

## ⚙️ Methodology

### 1. Resume and Job Description Processing

The system accepts:

- Job descriptions in text format.
- Multiple resumes in PDF/DOCX format.
- Optional GitHub profile links.

Resume text is extracted using:

- `pdfplumber`
- `python-docx`

Text preprocessing includes:

- Tokenization
- Stopword removal
- Lemmatization
- Lowercasing

spaCy is used to improve text consistency and prepare data for further processing.

### 2. BERT-Based Semantic Similarity

BERT generates contextual embeddings for job descriptions and resumes.

The system uses these embeddings to calculate cosine similarity, measuring how closely a candidate's resume matches the job requirements.

**Cosine Similarity Formula:**

\[
Similarity(A,B)=\frac{A\cdot B}{||A||\,||B||}
\]

### 3. Intelligent Skill Extraction

spaCy PhraseMatcher is used to identify technical skills from resumes and job descriptions.

The system identifies:

- Matched skills
- Missing skills
- Required technical competencies

**Skill Match Formula:**

\[
Skill\ Score=\frac{Matched\ Skills}{Total\ Required\ Skills}
\]

### 4. GitHub Profile Analysis

The system incorporates GitHub profile information to assess practical development experience.

Evaluation metrics include:

- GitHub followers
- Repository stars
- Repository forks
- Programming language diversity
- Recent repository activity

These metrics contribute to the overall candidate evaluation.

---

## 📊 Candidate Scoring Mechanism

| Evaluation Parameter | Weightage |
|---|---:|
| Semantic Similarity Score | 60% |
| Skill Match Score | 30% |
| GitHub Performance Score | 10% |
| **Total** | **100%** |

### Final Score Formula

\[
\boxed{Final=0.6(Similarity)+0.3(Skill)+0.1(GitHub)}
\]

The three normalized evaluation scores are combined to calculate the final candidate ranking score.

## 💡 Feedback Generation

IntelliHire generates personalized recommendations based on evaluation results.

| Evaluation Result | Recommendation |
|---|---|
| Low semantic similarity | Improve resume relevance to the job description |
| Missing required skills | Learn and develop the identified technical skills |
| Low GitHub performance | Improve practical project contributions and portfolio |

## 📈 Output and Visualization

The application presents:

- Ranked candidate lists.
- Final candidate score comparisons.
- Semantic similarity comparisons.
- Skill match analysis.
- GitHub performance evaluation.
- Missing skill identification.
- Personalized candidate feedback.

These visualizations help recruiters interpret candidate performance across multiple evaluation parameters.

---

## 🔄 Application Workflow

```mermaid
sequenceDiagram
    actor Recruiter
    participant UI as Streamlit Dashboard
    participant NLP as NLP Processing
    participant BERT as BERT Model
    participant GH as GitHub Analysis
    participant Engine as Scoring Engine

    Recruiter->>UI: Enter Job Description
    Recruiter->>UI: Upload Resumes
    UI->>NLP: Extract and Preprocess Text
    NLP->>BERT: Generate Embeddings
    BERT->>Engine: Semantic Similarity Score
    NLP->>Engine: Skill Match Score
    UI->>GH: Fetch GitHub Profile Metrics
    GH->>Engine: GitHub Performance Score
    Engine->>Engine: Calculate Final Weighted Score
    Engine->>UI: Return Candidate Rankings
    UI->>Recruiter: Display Ranking and Feedback
```

---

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

*Note: This is an illustrative project structure. Update it to match the actual files and folders in your repository.*

---

## 🚀 Installation and Setup

### Prerequisites

- Python 3.10 or above
- pip package manager
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/G-gunjan/Resume-Screening-System.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Resume-Screening-System
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Download spaCy Language Model

```bash
python -m spacy download en_core_web_sm
```

### Step 6: Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access the application.

---

## 🎯 Applications

- Automated recruitment and talent acquisition.
- Resume screening and candidate shortlisting.
- Job description and candidate matching.
- Technical recruitment assessment.
- Candidate skill gap identification.
- Campus placement and career assessment.

## ⚠️ Limitations

- Limited predefined skill set.
- Dependence on GitHub profile availability.
- Computational cost associated with BERT.
- GitHub activity alone cannot fully represent a candidate's technical abilities.

## 🔮 Future Enhancements

- 🌐 Multilingual resume screening.
- 🔗 LinkedIn profile integration.
- 🧠 Dynamic skill extraction.
- 🔍 Explainable AI for transparent candidate evaluation.
- ⚡ Improved scalability and processing performance.
- 🤖 Advanced AI-based candidate recommendations.



## 📜 License

Refer to the repository's `LICENSE` file for licensing information.

---

<p align="center">
  <b>⭐ IntelliHire – Making Recruitment Smarter with Artificial Intelligence</b>
</p>

<p align="center">
  If you find this project interesting, consider giving the repository a star!
</p>
