import re


def calculate_match_score(resume_text: str, job_description: str) -> str:
    """
    Calculates a keyword-based match score between a resume and a job description.
    Identifies which required keywords are present and which are missing.

    Args:
        resume_text: The full extracted text content of the candidate's resume.
        job_description: The full text of the job description to compare against.

    Returns:
        A formatted report string with the match percentage, matched keywords,
        missing keywords, and a recommendation based on the score.
    """
    stop_words = {
        'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
        'of', 'with', 'by', 'from', 'is', 'are', 'was', 'were', 'be', 'been',
        'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could',
        'should', 'this', 'that', 'we', 'you', 'i', 'it', 'they', 'as', 'not',
        'their', 'our', 'your', 'its', 'who', 'which', 'when', 'where', 'how',
    }

    def clean(text):
        words = re.findall(r'\b[a-zA-Z][a-zA-Z+#.]{2,}\b', text.lower())
        return set(w for w in words if w not in stop_words)

    resume_words = clean(resume_text)
    job_words = clean(job_description)

    if not job_words:
        return "Error: Could not extract keywords from the job description."

    matched = resume_words & job_words
    missing = job_words - resume_words
    score = (len(matched) / len(job_words)) * 100

    if score >= 70:
        recommendation = "Strong match! Minor polishing recommended before submitting."
    elif score >= 50:
        recommendation = "Moderate match. Add missing keywords to improve ATS ranking."
    else:
        recommendation = "Weak match. Significant gaps to address before applying."

    return f"""
=== KEYWORD MATCH ANALYSIS ===
Overall Match Score: {score:.1f}%

Matched Keywords ({len(matched)} found in resume):
{', '.join(sorted(matched)[:30])}

Missing Keywords ({len(missing)} absent from resume):
{', '.join(sorted(missing)[:30])}

Recommendation: {recommendation}
"""


def get_resume_sections(resume_text: str) -> str:
    """
    Scans resume text to identify which standard resume sections are present or missing.
    Helps assess whether the resume has a complete, professional structure.

    Args:
        resume_text: The full extracted text of the resume.

    Returns:
        A formatted summary of detected sections and any recommended missing sections.
    """
    section_checks = {
        "Summary / Objective": r'\b(summary|objective|profile|about me)\b',
        "Education": r'\b(education|academic|degree|university|college|gpa)\b',
        "Work Experience": r'\b(experience|work history|employment|intern|internship)\b',
        "Skills": r'\b(skills|technical skills|competencies|technologies|proficiencies)\b',
        "Projects": r'\b(projects|portfolio|personal projects|academic projects)\b',
        "Certifications": r'\b(certification|certificate|certified|license|credential)\b',
        "Awards / Achievements": r'\b(awards|achievements|honors|recognition|accomplishments)\b',
        "Publications / Research": r'\b(publications|research|paper|journal|thesis)\b',
    }

    found = []
    missing = []

    for section, pattern in section_checks.items():
        if re.search(pattern, resume_text.lower()):
            found.append(section)
        else:
            missing.append(section)

    critical_missing = [s for s in missing if s in [
        "Education", "Work Experience", "Skills"
    ]]

    return f"""
=== RESUME STRUCTURE ANALYSIS ===
Sections Detected ({len(found)}):
  ✅ {chr(10)+"  ✅ ".join(found) if found else "None detected"}

Sections Not Found ({len(missing)}):
  ❌ {chr(10)+"  ❌ ".join(missing) if missing else "None — great structure!"}

Critical Missing Sections: {", ".join(critical_missing) if critical_missing else "None — all critical sections present!"}
"""
