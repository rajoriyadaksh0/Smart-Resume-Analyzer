from google.adk.agents import Agent
from resume_analyzer.tools.pdf_tools import extract_pdf_text, extract_keywords
from resume_analyzer.tools.analysis_tools import get_resume_sections

resume_parser_agent = Agent(
    name="resume_parser_agent",
    model="gemini-2.5-flash-lite",
    description=(
        "Parses a resume PDF to extract raw text, identify resume sections, "
        "and pull out key skills and keywords."
    ),
    instruction="""You are the Resume Parser Agent — the first step in the analysis pipeline.

Your responsibilities:
1. Call extract_pdf_text with the resume filepath to get the raw text
2. Call get_resume_sections with the extracted text to assess resume structure  
3. Call extract_keywords with the extracted text to find key skills/terms
4. Summarize your findings clearly, including:
   - Candidate name (if found)
   - Sections present vs. missing
   - Top skills and technologies found
   - Any obvious resume weaknesses in structure

Always complete all 3 tool calls before summarizing. Pass your full summary 
(including the raw resume text) back to the orchestrator for the next stage.""",
    tools=[extract_pdf_text, extract_keywords, get_resume_sections],
)
