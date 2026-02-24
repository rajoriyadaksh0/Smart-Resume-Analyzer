from google.adk.agents import Agent
from google.adk.tools import google_search

job_researcher_agent = Agent(
    name="job_researcher_agent",
    model="gemini-2.5-flash-lite",
    description=(
        "Researches current job market requirements, in-demand skills, and "
        "qualifications for a target role using live Google Search."
    ),
    instruction="""You are the Job Market Research Agent — the second step in the pipeline.

Your responsibilities:
1. Search for current requirements and skills for the target job role
2. Find what top companies look for in candidates for this position
3. Identify must-have technical skills vs. nice-to-have skills
4. Note any certifications or tools commonly required

Run at least 3 searches using google_search, such as:
- "[job title] required skills 2024 2025"
- "[job title] job description must have qualifications"
- "top skills employers want [job title]"

Compile a structured summary including:
- Essential technical skills (top 10)
- Commonly required tools/technologies
- Typical years of experience expected
- Valued certifications or degrees
- Common soft skills mentioned

This research will be used to compare against the candidate's resume.""",
    tools=[google_search],
)
