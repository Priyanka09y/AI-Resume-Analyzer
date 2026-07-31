from fpdf import FPDF
import io

def generate_pdf_report(match_score: float, skills: list[str], missing_keywords: list[str],
                          education: list[str], experience: str, feedback: str) -> bytes:
    """
    Builds a clean PDF summary of the resume analysis: match score,
    detected skills, missing skills, and AI feedback text.
    Returns raw PDF bytes, ready for Streamlit's download_button.
    """
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    # Title
    pdf.set_font("Helvetica", "B", 20)
    pdf.cell(0, 12, "ResumeIQ - Analysis Report", ln=True)
    pdf.ln(4)

    # Match Score
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, f"Match Score: {match_score}%", ln=True)
    pdf.ln(2)

    # Skills Detected
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 10, "Skills Detected:", ln=True)
    pdf.set_font("Helvetica", "", 11)
    pdf.multi_cell(0, 8, sanitize_text(", ".join(skills) if skills else "None detected"))
    pdf.ln(2)

    # Missing Skills
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 10, "Missing Skills (present in JD, absent from resume):", ln=True)
    pdf.set_font("Helvetica", "", 11)
    pdf.multi_cell(0, 8, sanitize_text(", ".join(missing_keywords) if missing_keywords else "None - good match!"))
    pdf.ln(2)

    # Experience
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 10, "Experience:", ln=True)
    pdf.set_font("Helvetica", "", 11)
    pdf.multi_cell(0, 8, sanitize_text(experience))
    pdf.ln(2)

    # Education
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 10, "Education:", ln=True)
    pdf.set_font("Helvetica", "", 11)
    for line in education:
        pdf.multi_cell(0, 8, sanitize_text(f"- {line}"))
    pdf.ln(2)

    # AI Feedback
    if feedback:
        pdf.set_font("Helvetica", "B", 12)
        pdf.cell(0, 10, "AI Feedback:", ln=True)
        pdf.set_font("Helvetica", "", 11)
        clean_feedback = feedback.replace("###", "").replace("**", "")
        pdf.multi_cell(0, 8, sanitize_text(clean_feedback))

    return bytes(pdf.output())

    # Title
    pdf.set_font("Helvetica", "B", 20)
    pdf.cell(0, 12, "ResumeIQ - Analysis Report", ln=True)
    pdf.ln(4)

    # Match Score
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, f"Match Score: {match_score}%", ln=True)
    pdf.ln(2)

    # Skills Detected
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 10, "Skills Detected:", ln=True)
    pdf.set_font("Helvetica", "", 11)
    pdf.multi_cell(0, 8, ", ".join(skills) if skills else "None detected")
    pdf.ln(2)

    # Missing Skills
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 10, "Missing Skills (present in JD, absent from resume):", ln=True)
    pdf.set_font("Helvetica", "", 11)
    pdf.multi_cell(0, 8, ", ".join(missing_keywords) if missing_keywords else "None - good match!")
    pdf.ln(2)

    # Experience
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 10, "Experience:", ln=True)
    pdf.set_font("Helvetica", "", 11)
    pdf.multi_cell(0, 8, experience)
    pdf.ln(2)

    # Education
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 10, "Education:", ln=True)
    pdf.set_font("Helvetica", "", 11)
    for line in education:
        pdf.multi_cell(0, 8, f"- {line}")
    pdf.ln(2)

    # AI Feedback
    if feedback:
        pdf.set_font("Helvetica", "B", 12)
        pdf.cell(0, 10, "AI Feedback:", ln=True)
        pdf.set_font("Helvetica", "", 11)
        # Strip markdown headers (###) since plain PDF text doesn't render them
        clean_feedback = feedback.replace("###", "").replace("**", "")
        pdf.multi_cell(0, 8, clean_feedback)

    # Return as bytes
    return bytes(pdf.output())
from fpdf import FPDF
import io

def sanitize_text(text: str) -> str:
    """
    Replaces common Unicode characters (smart quotes, em-dashes, bullets)
    with Latin-1 safe equivalents, since the default PDF font only
    supports Latin-1 encoding.
    """
    replacements = {
        "—": "-",   # em-dash
        "–": "-",   # en-dash
        "'": "'",   # curly apostrophe
        "'": "'",
        """: '"',   # curly quotes
        """: '"',
        "…": "...",
        "•": "-",
        "✨": "",
        "📥": "",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    # Catch-all: strip any remaining non-Latin-1 characters
    return text.encode("latin-1", errors="ignore").decode("latin-1")