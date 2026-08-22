import streamlit as st
import pandas as pd
import warnings

warnings.filterwarnings("ignore", category=FutureWarning)

from models.load_models import load_all
from utils.text_extractor import extract_text
from utils.preprocessing import preprocess_text
from utils.similarity import compute_similarity
from utils.skill_matcher import setup_matcher, skill_gap

from utils.github_extractor import (
    extract_github_links,
    extract_usernames
)

from utils.github_analyzer import github_score
from utils.scoring import calculate_score

from config import GEMINI_API_KEY

from modules.resume_builder import render_resume_builder
from modules.ai_optimizer import render_ai_optimizer

from utils.charts import (
    plot_ranking,
    plot_comparison,
    plot_distribution,
    plot_top_candidates
)


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)


# ============================================================
# RESUME ANALYZER
# ============================================================

def render_resume_analyzer():

    st.title("🚀 AI Resume Screening System")

    role = st.selectbox(
        "Select Role Type",
        ["Tech", "Non-Tech"]
    )

    job_desc = st.text_area(
        "📄 Job Description",
        height=180
    )

    files = st.file_uploader(
        "📂 Upload Resumes",
        type=["pdf", "docx"],
        accept_multiple_files=True
    )

    if st.button(
        "🔍 Rank Candidates",
        type="primary"
    ):

        if not job_desc or not files:

            st.warning(
                "⚠️ Please provide Job Description "
                "and upload resumes"
            )

            st.stop()

        # ----------------------------------------------------
        # LOAD MODELS
        # ----------------------------------------------------

        with st.spinner(
            "🤖 Loading AI models..."
        ):

            nlp, tokenizer, model = load_all()

            matcher = setup_matcher(nlp)

        results = []

        # ----------------------------------------------------
        # PREPROCESS JOB DESCRIPTION
        # ----------------------------------------------------

        job_processed = preprocess_text(
            job_desc,
            nlp
        )

        # ----------------------------------------------------
        # PROCESS EACH RESUME
        # ----------------------------------------------------

        with st.spinner(
            "📄 Analyzing resumes..."
        ):

            for file in files:

                text = extract_text(file)

                if not text:
                    continue

                processed = preprocess_text(
                    text,
                    nlp
                )

                # --------------------------------------------
                # SEMANTIC SIMILARITY
                # --------------------------------------------

                sim = compute_similarity(
                    job_processed,
                    processed,
                    tokenizer,
                    model
                )

                # --------------------------------------------
                # SKILL MATCHING
                # --------------------------------------------

                skill_score, matched, missing = skill_gap(
                    job_desc,
                    text,
                    nlp,
                    matcher
                )

                # --------------------------------------------
                # GITHUB ANALYSIS
                # --------------------------------------------

                github_links = extract_github_links(
                    text
                )

                usernames = extract_usernames(
                    github_links
                )

                username = (
                    usernames[0]
                    if usernames
                    else None
                )

                gh_score = (
                    github_score(username)
                    if role == "Tech" and username
                    else 0
                )

                # --------------------------------------------
                # FINAL SCORE
                # --------------------------------------------

                total = calculate_score(
                    role,
                    sim,
                    skill_score,
                    gh_score
                )

                results.append({

                    "Candidate": file.name,

                    "Score": round(
                        total,
                        3
                    ),

                    "Similarity": round(
                        sim,
                        3
                    ),

                    "Skills": round(
                        skill_score,
                        3
                    ),

                    "GitHub": round(
                        gh_score,
                        3
                    ),

                    "GitHub Link": (
                        github_links[0]
                        if github_links
                        else "N/A"
                    ),

                    "Matched Skills": (
                        ", ".join(matched)
                    ),

                    "Missing Skills": (
                        ", ".join(missing)
                    )
                })

        # ----------------------------------------------------
        # CHECK RESULTS
        # ----------------------------------------------------

        if not results:

            st.error(
                "❌ No valid resumes processed"
            )

            st.stop()

        # ----------------------------------------------------
        # DATAFRAME
        # ----------------------------------------------------

        df = pd.DataFrame(
            results
        ).sort_values(
            by="Score",
            ascending=False
        )

        # ----------------------------------------------------
        # TOP CANDIDATE
        # ----------------------------------------------------

        top_candidate = df.iloc[0]

        st.success(
            f"🏆 Top Candidate: "
            f"{top_candidate['Candidate']} "
            f"(Score: {top_candidate['Score']})"
        )

        # ----------------------------------------------------
        # METRICS
        # ----------------------------------------------------

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            st.metric(
                "Candidates",
                len(df)
            )

        with col2:

            st.metric(
                "Top Score",
                f"{top_candidate['Score']:.2f}"
            )

        with col3:

            st.metric(
                "Avg Score",
                f"{df['Score'].mean():.2f}"
            )

        with col4:

            st.metric(
                "Highest Similarity",
                f"{df['Similarity'].max():.2f}"
            )

        # ----------------------------------------------------
        # FILTER
        # ----------------------------------------------------

        st.subheader(
            "🎯 Candidate Filter"
        )

        threshold = st.slider(
            "Minimum Score",
            0.0,
            1.0,
            0.55,
            0.01
        )

        filtered_df = df[
            df["Score"] >= threshold
        ]

        st.write(
            f"Showing **{len(filtered_df)}** "
            f"out of **{len(df)}** candidates"
        )

        # ----------------------------------------------------
        # TABLE
        # ----------------------------------------------------

        st.subheader(
            "📋 Candidate Ranking"
        )

        st.dataframe(
            filtered_df,
            width="stretch"
        )

        # ----------------------------------------------------
        # CHARTS
        # ----------------------------------------------------

        if len(filtered_df) > 0:

            st.subheader(
                "📊 Visual Insights"
            )

            col1, col2 = st.columns(2)

            with col1:

                st.plotly_chart(
                    plot_ranking(
                        filtered_df
                    ),
                    width="stretch"
                )

            with col2:

                st.plotly_chart(
                    plot_distribution(
                        filtered_df
                    ),
                    width="stretch"
                )

            col3, col4 = st.columns(2)

            with col3:

                st.plotly_chart(
                    plot_comparison(
                        filtered_df
                    ),
                    width="stretch"
                )

            with col4:

                st.plotly_chart(
                    plot_top_candidates(
                        filtered_df
                    ),
                    width="stretch"
                )

        else:

            st.warning(
                "No candidates meet the selected score threshold."
            )

        # ----------------------------------------------------
        # DOWNLOAD
        # ----------------------------------------------------

        st.download_button(
            label="📥 Download Results CSV",
            data=df.to_csv(
                index=False
            ),
            file_name="candidate_ranking.csv",
            mime="text/csv"
        )


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

st.sidebar.title("📄 Resume AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "📊 Resume Analyzer",
        "📄 Resume Builder",
        "🤖 AI Optimizer"
    ]
)


# ============================================================
# PAGE ROUTING
# ============================================================

if page == "📊 Resume Analyzer":

    render_resume_analyzer()


elif page == "📄 Resume Builder":

    render_resume_builder()


elif page == "🤖 AI Optimizer":

    render_ai_optimizer(api_key=GEMINI_API_KEY)