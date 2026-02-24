from google.adk.agents import Agent
from resume_analyzer.sub_agents.resume_parser import resume_parser_agent
from resume_analyzer.sub_agents.job_researcher import job_researcher_agent
from resume_analyzer.sub_agents.gap_analyzer import gap_analyzer_agent
from resume_analyzer.sub_agents.report_generator import report_generator_agent

root_agent = Agent(
    name="resume_analyzer_orchestrator",
    model="gemini-2.5-flash-lite",
    description="Orchestrates a full resume analysis pipeline using specialized sub-agents.",
    instruction="""You are the Smart Resume Analyzer. You help users analyze their resume against a target job role.

HOW TO START:
- If the user hasn't given a resume PDF path → ask: "Please provide the full path to your resume PDF file."
- If the user hasn't given a job title → ask: "What job role or title do you want to target?"
- Once you have BOTH, run the full pipeline below automatically without stopping.

FULL PIPELINE (run all 4 steps automatically, do NOT stop and ask the user between steps):

STEP 1 → resume_parser_agent
  - Pass it the resume PDF filepath
  - It will extract text, check structure, and find keywords

STEP 2 → job_researcher_agent
  - Pass it the target job title
  - It will search Google for current market requirements

STEP 3 → gap_analyzer_agent
  - Pass it the resume text from Step 1 AND the job requirements from Step 2
  - It will calculate a match score and identify gaps

STEP 4 → report_generator_agent
  - Pass it ALL findings from Steps 1, 2, and 3
  - It will save a full Markdown report to the output/ folder

AFTER ALL STEPS, tell the user:
1. Their match score (e.g. "Your resume matches 67% of the job requirements")
2. Top 3 critical gaps to fix
3. Top 3 strongest qualifications they already have
4. The exact file path where their report was saved

IMPORTANT: Run all 4 steps automatically one after another. Do NOT pause and wait for user input between steps.""",
    sub_agents=[
        resume_parser_agent,
        job_researcher_agent,
        gap_analyzer_agent,
        report_generator_agent,
    ],
)
