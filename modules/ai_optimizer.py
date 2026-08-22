import streamlit as st
import streamlit.components.v1 as components
import json
import re
import difflib
import html
from io import BytesIO

try:
    from google import genai
except ImportError:
    genai = None

from utils.text_extractor import extract_text
from config import GEMINI_API_KEY, GEMINI_MODEL


# ============================================================
# JSON EXTRACTION
# ============================================================

def extract_json(text):
    if not text:
        return None

    text = text.strip()
    text = re.sub(r"^```json\s*", "", text, flags=re.IGNORECASE)
    text = re.sub(r"^```\s*", "", text)
    text = re.sub(r"\s*```$", "", text)

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group(0))
            except json.JSONDecodeError:
                return None
    return None


# ============================================================
# AI RESUME OPTIMIZATION
# ============================================================

def optimize_resume(resume_text, job_description, api_key):
    if genai is None:
        raise ImportError("google-genai is not installed.\nRun: pip install google-genai")

    if not api_key:
        raise ValueError("Gemini API key is missing.")

    client = genai.Client(api_key=api_key)

    prompt = f"""
You are an expert ATS resume writer and optimizer.

Your task is to rewrite the given resume so it becomes clean, professional and ATS-friendly while matching the target job description.

STRICT RULES:
1. Do NOT invent any experience, projects, skills, education, certifications or achievements.
2. Only improve wording and structure of existing information.
3. Use keywords from the job description ONLY when they truly match the candidate's experience.
4. Keep the resume concise and professional.

OUTPUT FORMAT RULES (very important):
- Return the COMPLETE optimized resume as plain text.
- Use this exact structure:

FULL NAME (in CAPITALS)
City, State | email@example.com | linkedin.com/in/xxx | github.com/xxx

PROFESSIONAL SUMMARY
One short powerful paragraph.

EDUCATION
College Name, City
Degree Name | Start – End

SKILLS
Category: skill1, skill2, skill3
Category: skill1, skill2

EXPERIENCE
Job Title — Company Name | Start – End
• Bullet point 1
• Bullet point 2

PROJECTS
Project Name
• Bullet point 1
• Bullet point 2

CERTIFICATIONS
• Certification name

- Always put the date on the SAME line as the job/project title, separated by " | ".
- Always use the bullet character "•".
- Do not use markdown.
- Do not add extra blank lines unnecessarily.

RESUME:
{resume_text}

TARGET JOB DESCRIPTION:
{job_description}

Return ONLY valid JSON with this structure:
{{
  "ats_score": 0-100,
  "match_level": "Low/Medium/High",
  "matching_skills": [],
  "missing_skills": [],
  "important_keywords": [],
  "changes": [
    {{
      "section": "",
      "original": "",
      "optimized": "",
      "reason": ""
    }}
  ],
  "optimized_resume": "THE COMPLETE CLEAN RESUME TEXT HERE",
  "summary_suggestion": "",
  "action_plan": []
}}
"""

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    result = extract_json(response.text)
    if result is None:
        raise ValueError("AI returned an invalid JSON response.")
    return result


# ============================================================
# CLEAN DIFF
# ============================================================

def generate_diff(original, optimized):
    original_words = original.split()
    optimized_words = optimized.split()
    matcher = difflib.SequenceMatcher(None, original_words, optimized_words)
    html_parts = []

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        orig = html.escape(" ".join(original_words[i1:i2]))
        opt = html.escape(" ".join(optimized_words[j1:j2]))

        if tag == "equal":
            html_parts.append(opt)
        elif tag == "replace":
            html_parts.append(
                f'<span style="background:#5c2020;color:#ffb3b3;text-decoration:line-through;'
                f'padding:2px 5px;border-radius:4px;margin-right:4px;">{orig}</span>'
                f'<span style="background:#194d2a;color:#b7ffc7;padding:2px 5px;border-radius:4px;">{opt}</span>'
            )
        elif tag == "delete":
            html_parts.append(
                f'<span style="background:#5c2020;color:#ffb3b3;text-decoration:line-through;'
                f'padding:2px 5px;border-radius:4px;">{orig}</span>'
            )
        elif tag == "insert":
            html_parts.append(
                f'<span style="background:#194d2a;color:#b7ffc7;padding:2px 5px;border-radius:4px;">{opt}</span>'
            )
    return " ".join(html_parts)


# ============================================================
# PROFESSIONAL HTML PREVIEW
# ============================================================

def render_resume_html(resume_text: str) -> str:
    if not resume_text:
        return "<p style='color:#888'>No content</p>"

    lines = [l.rstrip() for l in resume_text.splitlines()]
    html_parts = []

    def is_section(line):
        clean = line.strip().lower()
        return clean in {
            "professional summary", "summary", "objective", "education",
            "experience", "work experience", "projects", "skills",
            "technical skills", "certifications", "achievements",
            "internships", "languages", "awards"
        } or (len(line) < 32 and line.isupper() and line.strip())

    # ---- Name ----
    i = 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    name = lines[i].strip() if i < len(lines) else ""
    i += 1

    # ---- Contact ----
    contact = []
    contact_kw = ["@", "linkedin", "github", "leetcode", "phone", "+91", "http", "www.", "|"]
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if any(k in line.lower() for k in contact_kw) and len(line) < 160:
            contact.append(line)
            i += 1
        else:
            break

    html_parts.append("""
    <div style="font-family:'Segoe UI',Arial,Helvetica,sans-serif;color:#111;line-height:1.5;font-size:13.5px;max-width:820px;margin:0 auto;">
    """)

    if name:
        html_parts.append(f"""
        <div style="text-align:center;font-size:26px;font-weight:700;letter-spacing:0.6px;margin-bottom:6px;">
            {html.escape(name)}
        </div>
        """)

    if contact:
        contact_str = " &nbsp;•&nbsp; ".join(html.escape(c) for c in contact)
        html_parts.append(f"""
        <div style="text-align:center;font-size:12px;color:#444;margin-bottom:14px;">
            {contact_str}
        </div>
        """)

    html_parts.append('<hr style="border:none;border-top:2px solid #222;margin:0 0 18px 0;">')

    # ---- Body ----
    for line in lines[i:]:
        stripped = line.strip()
        if not stripped:
            html_parts.append('<div style="height:8px;"></div>')
            continue

        # Section heading
        if is_section(stripped):
            html_parts.append(f"""
            <div style="font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:0.8px;margin-top:18px;margin-bottom:3px;">
                {html.escape(stripped)}
            </div>
            <hr style="border:none;border-top:1.3px solid #666;margin:0 0 9px 0;">
            """)
            continue

        # Bullet
        if stripped.startswith(("•", "-", "*", "▪", "●")):
            text = stripped.lstrip("•-*▪●○ ").strip()
            html_parts.append(f"""
            <div style="margin:0 0 5px 16px;padding-left:2px;">• {html.escape(text)}</div>
            """)
            continue

        # Job / Project title + date
        if ("|" in stripped or "–" in stripped or " - " in stripped) and len(stripped) < 130:
            parts = re.split(r"\s[\|–-]\s", stripped, maxsplit=1)
            if len(parts) == 2:
                title, date = parts[0].strip(), parts[1].strip()
                html_parts.append(f"""
                <div style="display:flex;justify-content:space-between;align-items:baseline;margin:10px 0 3px 0;font-weight:600;">
                    <span>{html.escape(title)}</span>
                    <span style="font-weight:500;font-size:12.5px;color:#333;white-space:nowrap;margin-left:12px;">
                        {html.escape(date)}
                    </span>
                </div>
                """)
            else:
                html_parts.append(f'<div style="font-weight:600;margin:8px 0 3px 0;">{html.escape(stripped)}</div>')
            continue

        # Normal text
        html_parts.append(f'<div style="margin-bottom:5px;">{html.escape(stripped)}</div>')

    html_parts.append("</div>")
    return "".join(html_parts)


# ============================================================
# PDF GENERATOR
# ============================================================

def create_pdf(resume_text: str):
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
        from reportlab.platypus import (
            SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
        )
        from reportlab.lib import colors
        from reportlab.lib.units import mm
        from xml.sax.saxutils import escape
    except ImportError:
        raise ImportError("reportlab is not installed.\nRun: pip install reportlab")

    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer, pagesize=A4,
        rightMargin=15*mm, leftMargin=15*mm,
        topMargin=12*mm, bottomMargin=12*mm,
        title="Optimized Resume"
    )

    styles = getSampleStyleSheet()

    name_style = ParagraphStyle(
        "Name", parent=styles["Normal"],
        fontName="Helvetica-Bold", fontSize=18, leading=22,
        alignment=TA_CENTER, spaceAfter=3
    )
    contact_style = ParagraphStyle(
        "Contact", parent=styles["Normal"],
        fontName="Helvetica", fontSize=9, leading=12,
        alignment=TA_CENTER, spaceAfter=6, textColor=colors.HexColor("#333")
    )
    section_style = ParagraphStyle(
        "Section", parent=styles["Normal"],
        fontName="Helvetica-Bold", fontSize=11, leading=14,
        spaceBefore=11, spaceAfter=2
    )
    body_style = ParagraphStyle(
        "Body", parent=styles["Normal"],
        fontName="Helvetica", fontSize=9.5, leading=13, spaceAfter=3
    )
    bullet_style = ParagraphStyle(
        "Bullet", parent=body_style,
        leftIndent=11, firstLineIndent=-8, spaceAfter=2.5
    )
    role_style = ParagraphStyle(
        "Role", parent=styles["Normal"],
        fontName="Helvetica-Bold", fontSize=10, leading=13,
        spaceBefore=5, spaceAfter=1
    )
    date_style = ParagraphStyle(
        "Date", parent=styles["Normal"],
        fontName="Helvetica", fontSize=9, leading=12, alignment=TA_RIGHT
    )

    story = []
    lines = [l.rstrip() for l in resume_text.splitlines()]

    # Name
    i = 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines):
        story.append(Paragraph(escape(lines[i].strip()), name_style))
        i += 1

    # Contact
    contact = []
    kw = ["@", "linkedin", "github", "leetcode", "phone", "+91", "http", "www."]
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if any(k in line.lower() for k in kw) and len(line) < 160:
            contact.append(line)
            i += 1
        else:
            break
    if contact:
        story.append(Paragraph(escape("  •  ".join(contact)), contact_style))
        story.append(HRFlowable(width="100%", thickness=1.3, color=colors.black, spaceAfter=8))

    section_names = {
        "professional summary", "summary", "objective", "education",
        "experience", "work experience", "projects", "skills",
        "technical skills", "certifications", "achievements",
        "internships", "languages", "awards"
    }

    while i < len(lines):
        line = lines[i].strip()
        i += 1
        if not line:
            story.append(Spacer(1, 4))
            continue

        lower = line.lower()

        # Section
        if lower in section_names or (len(line) < 32 and line.isupper()):
            story.append(Paragraph(escape(line.upper()), section_style))
            story.append(HRFlowable(width="100%", thickness=0.9, color=colors.grey, spaceAfter=5))
            continue

        # Bullet
        if line.startswith(("•", "-", "*", "▪", "●")):
            text = line.lstrip("•-*▪●○ ").strip()
            story.append(Paragraph(f"• {escape(text)}", bullet_style))
            continue

        # Title + Date
        if ("|" in line or "–" in line or " - " in line) and len(line) < 130:
            parts = re.split(r"\s[\|–-]\s", line, maxsplit=1)
            if len(parts) == 2:
                title, date = parts[0].strip(), parts[1].strip()
                data = [[
                    Paragraph(escape(title), role_style),
                    Paragraph(escape(date), date_style)
                ]]
                t = Table(data, colWidths=[135*mm, 40*mm])
                t.setStyle(TableStyle([
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 0),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ]))
                story.append(t)
            else:
                story.append(Paragraph(escape(line), role_style))
            continue

        story.append(Paragraph(escape(line), body_style))

    doc.build(story)
    buffer.seek(0)
    return buffer


# ============================================================
# UI
# ============================================================

def render_ai_optimizer(api_key=None):
    if api_key is None:
        api_key = GEMINI_API_KEY

    st.title("🤖 AI Resume Optimizer")
    st.caption("Upload resume → AI optimizes it → Review each change → Edit → Download clean PDF")
    st.divider()

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("📄 Upload Resume")
        uploaded = st.file_uploader("PDF or DOCX", type=["pdf", "docx"])
    with col2:
        st.subheader("💼 Target Job")
        job_desc = st.text_area("Job Description", height=240, placeholder="Paste full job description...")

    if st.button("✨ Analyze & Optimize", type="primary", use_container_width=True):
        if not uploaded:
            st.warning("Please upload a resume.")
            return
        if not job_desc.strip():
            st.warning("Please enter the job description.")
            return
        if not api_key:
            st.error("Gemini API key is not configured.")
            return

        with st.spinner("Extracting text..."):
            try:
                resume_text = extract_text(uploaded)
            except Exception as e:
                st.error(f"Extraction failed: {e}")
                return
        if not resume_text:
            st.error("Could not extract text.")
            return

        st.session_state["original_resume"] = resume_text

        with st.spinner("AI is optimizing your resume..."):
            try:
                result = optimize_resume(resume_text, job_desc, api_key)
            except Exception as e:
                st.error(f"Optimization failed: {e}")
                return

        st.session_state["optimization_result"] = result
        st.session_state["ai_resume"] = result.get("optimized_resume", resume_text)
        st.session_state["accepted_changes"] = {}
        st.session_state["resume_editor"] = st.session_state["ai_resume"]
        st.success("AI analysis completed!")

    result = st.session_state.get("optimization_result")
    if not result:
        return

    original = st.session_state.get("original_resume", "")
    ai_resume = st.session_state.get("ai_resume", original)

    # ---------- ATS ----------
    st.divider()
    st.header("📊 ATS Analysis")
    score = min(100, max(0, float(result.get("ats_score", 0) or 0)))
    col1, col2, col3 = st.columns(3)
    col1.metric("ATS Score", f"{score:.0f}%")
    col2.metric("Match Level", result.get("match_level", "—"))
    col3.metric("Matching Skills", len(result.get("matching_skills", [])))
    st.progress(score / 100)

    c1, c2 = st.columns(2)
    with c1:
        st.subheader("✅ Matching Skills")
        for s in result.get("matching_skills", []) or ["None"]:
            st.write(f"✓ {s}")
    with c2:
        st.subheader("⚠️ Missing Skills")
        for s in result.get("missing_skills", []) or ["None"]:
            st.write(f"• {s}")

    # ---------- Side-by-side Preview ----------
    st.divider()
    st.header("👀 Original vs AI-Optimized")

    left, right = st.columns(2)

    with left:
        st.subheader("📄 Original")
        components.html(
            f"""
            <div style="
                background:#ffffff;
                padding:28px 32px;
                border-radius:10px;
                border:1px solid #ddd;
                font-family:Segoe UI,Arial,sans-serif;
                color:#111;
                max-height:620px;
                overflow-y:auto;
            ">
            {render_resume_html(original)}
            </div>
            """,
            height=650,
            scrolling=True
        )

    with right:
        st.subheader("🤖 AI Optimized")
        components.html(
            f"""
            <div style="
                background:#ffffff;
                padding:28px 32px;
                border-radius:10px;
                border:1px solid #ddd;
                font-family:Segoe UI,Arial,sans-serif;
                color:#111;
                max-height:620px;
                overflow-y:auto;
            ">
            {render_resume_html(ai_resume)}
            </div>
            """,
            height=650,
            scrolling=True
        )

    # ---------- Diff ----------
    st.divider()
    st.header("🔎 Word-level Diff")
    st.caption("🟢 Added / Improved 🔴 Removed / Replaced")
    st.markdown(
        f'<div style="background:#1e1f26;padding:22px;border-radius:10px;line-height:1.9;'
        f'font-size:14.5px;white-space:pre-wrap;border:1px solid #444;max-height:520px;overflow-y:auto;">'
        f'{generate_diff(original, ai_resume)}</div>',
        unsafe_allow_html=True
    )

    # ---------- Per-change Accept/Reject ----------
    st.divider()
    st.header("📝 Review Each Change")

    changes = result.get("changes", [])
    if "accepted_changes" not in st.session_state:
        st.session_state["accepted_changes"] = {}

    if changes:
        for idx, ch in enumerate(changes):
            if not isinstance(ch, dict):
                continue
            key = f"change_{idx}"
            with st.expander(f"Change {idx+1}: {ch.get('section', 'Resume')}"):
                st.markdown("**🔴 Original**")
                st.error(ch.get("original") or "(empty)")
                st.markdown("**🟢 AI Version**")
                st.success(ch.get("optimized") or "(empty)")
                if ch.get("reason"):
                    st.info(f"💡 {ch['reason']}")

                a, r, s = st.columns([1, 1, 2])
                if a.button("✅ Accept", key=f"acc_{key}", use_container_width=True):
                    st.session_state["accepted_changes"][key] = "accepted"
                    st.rerun()
                if r.button("❌ Reject", key=f"rej_{key}", use_container_width=True):
                    st.session_state["accepted_changes"][key] = "rejected"
                    st.rerun()
                status = st.session_state["accepted_changes"].get(key)
                if status == "accepted":
                    s.success("Accepted")
                elif status == "rejected":
                    s.warning("Rejected")
                else:
                    s.info("Pending")
    else:
        st.info("No detailed changes returned by AI.")

    # ---------- Global buttons ----------
    st.divider()
    st.header("⚡ Apply Decisions")
    b1, b2, b3 = st.columns(3)
    if b1.button("✅ Accept All", type="primary", use_container_width=True):
        st.session_state["ai_resume"] = result.get("optimized_resume", original)
        st.session_state["resume_editor"] = st.session_state["ai_resume"]
        st.session_state["accepted_changes"] = {f"change_{i}": "accepted" for i in range(len(changes))}
        st.rerun()
    if b2.button("❌ Reject All", use_container_width=True):
        st.session_state["ai_resume"] = original
        st.session_state["resume_editor"] = original
        st.session_state["accepted_changes"] = {f"change_{i}": "rejected" for i in range(len(changes))}
        st.rerun()
    if b3.button("↩️ Reset", use_container_width=True):
        st.session_state["ai_resume"] = original
        st.session_state["resume_editor"] = original
        st.session_state["accepted_changes"] = {}
        st.rerun()

    # ---------- Manual Edit ----------
    st.divider()
    st.header("✏️ Edit Manually")
    st.caption("This is the final version that will be downloaded as PDF.")

    if "resume_editor" not in st.session_state:
        st.session_state["resume_editor"] = ai_resume

    edited = st.text_area("Editable Resume", height=580, key="resume_editor")
    st.session_state["ai_resume"] = edited

    # ---------- Final Preview ----------
    st.divider()
    st.header("👀 Final Preview (PDF Style)")

    components.html(
        f"""
        <div style="
            background:#ffffff;
            padding:36px 40px;
            border-radius:12px;
            border:1px solid #ddd;
            box-shadow:0 4px 16px rgba(0,0,0,0.1);
            font-family:Segoe UI,Arial,sans-serif;
            color:#111;
            max-height:720px;
            overflow-y:auto;
        ">
        {render_resume_html(edited)}
        </div>
        """,
        height=750,
        scrolling=True
    )

    # ---------- Download ----------
    st.divider()
    st.header("📥 Download")
    if edited.strip():
        try:
            pdf = create_pdf(edited)
            st.download_button(
                "📄 Download Optimized Resume (PDF)",
                data=pdf,
                file_name="optimized_resume.pdf",
                mime="application/pdf",
                type="primary",
                use_container_width=True
            )
        except Exception as e:
            st.error(f"PDF generation failed: {e}")
    else:
        st.warning("Resume is empty.")