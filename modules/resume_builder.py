import streamlit as st
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    HRFlowable,
    Table,
    TableStyle,
)
from io import BytesIO


def create_resume_pdf(data):
    """Generate ATS-friendly PDF resume."""

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=35,
        bottomMargin=35,
    )

    styles = getSampleStyleSheet()

    name_style = ParagraphStyle(
        "Name",
        parent=styles["Title"],
        fontSize=20,
        leading=24,
        alignment=TA_CENTER,
        spaceAfter=6,
    )

    contact_style = ParagraphStyle(
        "Contact",
        parent=styles["Normal"],
        fontSize=9,
        leading=13,
        alignment=TA_CENTER,
        spaceAfter=12,
    )

    section_style = ParagraphStyle(
        "Section",
        parent=styles["Heading2"],
        fontSize=11,
        leading=14,
        spaceBefore=8,
        spaceAfter=5,
        textColor=colors.black,
    )

    body_style = ParagraphStyle(
        "Body",
        parent=styles["Normal"],
        fontSize=9,
        leading=13,
        spaceAfter=4,
    )

    small_style = ParagraphStyle(
        "Small",
        parent=styles["Normal"],
        fontSize=8.5,
        leading=12,
    )

    story = []

    # HEADER
    story.append(
        Paragraph(
            data["name"].strip() or "Your Name",
            name_style
        )
    )

    contact_parts = []

    if data["email"].strip():
        contact_parts.append(data["email"].strip())

    if data["phone"].strip():
        contact_parts.append(data["phone"].strip())

    if data["location"].strip():
        contact_parts.append(data["location"].strip())

    if data["linkedin"].strip():
        contact_parts.append(data["linkedin"].strip())

    if data["github"].strip():
        contact_parts.append(data["github"].strip())

    story.append(
        Paragraph(
            " | ".join(contact_parts),
            contact_style
        )
    )

    story.append(
        HRFlowable(
            width="100%",
            thickness=1,
            color=colors.black,
            spaceAfter=8,
        )
    )

    # SUMMARY
    if data["summary"].strip():

        story.append(
            Paragraph("PROFESSIONAL SUMMARY", section_style)
        )

        story.append(
            Paragraph(
                data["summary"].strip(),
                body_style
            )
        )

    # EDUCATION

    if data["education"]:
        story.append(
            Paragraph("EDUCATION", section_style)
        )

        for edu in data["education"]:

            title = edu["degree"].strip()

            if edu["institution"].strip():
                title += f" — {edu['institution'].strip()}"

            story.append(
                Paragraph(
                    f"<b>{title}</b>",
                    body_style
                )
            )

            details = []

            if edu["year"].strip():
                details.append(edu["year"].strip())

            if edu["grade"].strip():
                details.append(edu["grade"].strip())

            if details:
                story.append(
                    Paragraph(
                        " | ".join(details),
                        small_style
                    )
                )

    # EXPERIENCE
    if data["experience"]:

        story.append(
            Paragraph("EXPERIENCE", section_style)
        )

        for exp in data["experience"]:

            title = exp["role"].strip()

            if exp["company"].strip():
                title += f" — {exp['company'].strip()}"

            story.append(
                Paragraph(
                    f"<b>{title}</b>",
                    body_style
                )
            )

            if exp["duration"].strip():
                story.append(
                    Paragraph(
                        exp["duration"].strip(),
                        small_style
                    )
                )

            if exp["description"].strip():

                descriptions = exp["description"].split("\n")

                for item in descriptions:

                    item = item.strip()

                    if item:
                        story.append(
                            Paragraph(
                                f"• {item}",
                                body_style
                            )
                        )

    # PROJECTS
    if data["projects"]:

        story.append(
            Paragraph("PROJECTS", section_style)
        )

        for project in data["projects"]:

            story.append(
                Paragraph(
                    f"<b>{project['name'].strip()}</b>",
                    body_style
                )
            )

            if project["technologies"].strip():
                story.append(
                    Paragraph(
                        f"<b>Technologies:</b> "
                        f"{project['technologies'].strip()}",
                        small_style
                    )
                )

            if project["description"].strip():

                for item in project["description"].split("\n"):

                    item = item.strip()

                    if item:
                        story.append(
                            Paragraph(
                                f"• {item}",
                                body_style
                            )
                        )

    # ---------------------------------------------------------
    # SKILLS
    # ---------------------------------------------------------

    if data["skills"].strip():

        story.append(
            Paragraph("TECHNICAL SKILLS", section_style)
        )

        story.append(
            Paragraph(
                data["skills"].strip(),
                body_style
            )
        )

    # ---------------------------------------------------------
    # CERTIFICATIONS
    # ---------------------------------------------------------

    if data["certifications"].strip():

        story.append(
            Paragraph("CERTIFICATIONS", section_style)
        )

        for item in data["certifications"].split("\n"):

            item = item.strip()

            if item:
                story.append(
                    Paragraph(
                        f"• {item}",
                        body_style
                    )
                )

    # ---------------------------------------------------------
    # ACHIEVEMENTS
    # ---------------------------------------------------------

    if data["achievements"].strip():

        story.append(
            Paragraph("ACHIEVEMENTS", section_style)
        )

        for item in data["achievements"].split("\n"):

            item = item.strip()

            if item:
                story.append(
                    Paragraph(
                        f"• {item}",
                        body_style
                    )
                )

    doc.build(story)

    buffer.seek(0)

    return buffer


def render_resume_builder():

    st.title("📄 Resume Builder")

    st.caption(
        "Create an ATS-friendly professional resume and download it as PDF."
    )

    # ---------------------------------------------------------
    # PERSONAL INFORMATION
    # ---------------------------------------------------------

    st.header("👤 Personal Information")

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input(
            "Full Name",
            placeholder="Gunjan Pandya"
        )

        email = st.text_input(
            "Email",
            placeholder="your.email@gmail.com"
        )

        phone = st.text_input(
            "Phone",
            placeholder="+91 XXXXX XXXXX"
        )

    with col2:

        location = st.text_input(
            "Location",
            placeholder="Nagpur, Maharashtra"
        )

        linkedin = st.text_input(
            "LinkedIn",
            placeholder="linkedin.com/in/yourprofile"
        )

        github = st.text_input(
            "GitHub",
            placeholder="github.com/yourusername"
        )

    # SUMMARY
    st.header("📝 Professional Summary")

    summary = st.text_area(
        "Summary",
        height=120,
        placeholder=(
            "A short 2–4 line professional summary highlighting "
            "your skills, experience and career goals."
        ),
    )

    # ---------------------------------------------------------
    # EDUCATION
    # ---------------------------------------------------------

    st.header("🎓 Education")

    education = []

    education_count = st.number_input(
        "Number of education entries",
        min_value=0,
        max_value=5,
        value=1,
        step=1,
    )

    for i in range(education_count):

        st.subheader(f"Education {i + 1}")

        col1, col2 = st.columns(2)

        with col1:

            degree = st.text_input(
                "Degree",
                key=f"degree_{i}",
                placeholder="B.Tech in Computer Science"
            )

            institution = st.text_input(
                "Institution",
                key=f"institution_{i}",
                placeholder="XYZ College of Engineering"
            )

        with col2:

            year = st.text_input(
                "Year",
                key=f"edu_year_{i}",
                placeholder="2022 - 2026"
            )

            grade = st.text_input(
                "CGPA / Percentage",
                key=f"grade_{i}",
                placeholder="8.5 CGPA"
            )

        education.append({
            "degree": degree,
            "institution": institution,
            "year": year,
            "grade": grade,
        })

    # EXPERIENCE

    st.header("💼 Work Experience")

    experience = []

    experience_count = st.number_input(
        "Number of experience entries",
        min_value=0,
        max_value=5,
        value=0,
        step=1,
    )

    for i in range(experience_count):

        st.subheader(f"Experience {i + 1}")

        role = st.text_input(
            "Job Role",
            key=f"role_{i}",
            placeholder="Machine Learning Intern"
        )

        company = st.text_input(
            "Company",
            key=f"company_{i}",
            placeholder="ABC Technologies"
        )

        duration = st.text_input(
            "Duration",
            key=f"duration_{i}",
            placeholder="June 2026 - August 2026"
        )

        description = st.text_area(
            "Responsibilities / Achievements",
            key=f"experience_description_{i}",
            height=120,
            placeholder=(
                "Built a machine learning model...\n"
                "Improved prediction accuracy...\n"
                "Developed a Streamlit dashboard..."
            ),
        )

        experience.append({
            "role": role,
            "company": company,
            "duration": duration,
            "description": description,
        })

    # PROJECTS

    st.header("🚀 Projects")

    projects = []

    project_count = st.number_input(
        "Number of projects",
        min_value=0,
        max_value=8,
        value=1,
        step=1,
    )

    for i in range(project_count):

        st.subheader(f"Project {i + 1}")

        project_name = st.text_input(
            "Project Name",
            key=f"project_name_{i}",
            placeholder="AI Resume Screening System"
        )

        technologies = st.text_input(
            "Technologies",
            key=f"project_tech_{i}",
            placeholder="Python, NLP, BERT, Streamlit"
        )

        description = st.text_area(
            "Project Description",
            key=f"project_description_{i}",
            height=120,
            placeholder=(
                "Developed an NLP-based resume screening system...\n"
                "Implemented BERT-based semantic matching..."
            ),
        )

        projects.append({
            "name": project_name,
            "technologies": technologies,
            "description": description,
        })

    # SKILLS

    st.header("🛠️ Technical Skills")

    skills = st.text_area(
        "Skills",
        height=100,
        placeholder=(
            "Python, Java, SQL, Machine Learning, "
            "Deep Learning, NLP, Streamlit, Power BI"
        ),
    )

    # CERTIFICATIONS

    st.header("📜 Certifications")

    certifications = st.text_area(
        "Certifications",
        height=100,
        placeholder=(
            "Google Data Analytics Certificate\n"
            "Machine Learning Specialization"
        ),
    )

    # ACHIEVEMENTS

    st.header("🏆 Achievements")

    achievements = st.text_area(
        "Achievements",
        height=100,
        placeholder=(
            "Winner of XYZ Hackathon\n"
            "Published research paper on..."
        ),
    )

    # BUILD RESUME

    st.divider()

    if st.button(
        "📄 Generate Resume",
        type="primary",
        width="stretch",
    ):

        data = {
            "name": name,
            "email": email,
            "phone": phone,
            "location": location,
            "linkedin": linkedin,
            "github": github,
            "summary": summary,
            "education": education,
            "experience": experience,
            "projects": projects,
            "skills": skills,
            "certifications": certifications,
            "achievements": achievements,
        }

        pdf = create_resume_pdf(data)

        st.success("Resume generated successfully!")

        st.download_button(
            label="⬇️ Download Resume PDF",
            data=pdf,
            file_name="professional_resume.pdf",
            mime="application/pdf",
            width="stretch",
        )

