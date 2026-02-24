# Smart Resume Analyzer

> An autonomous multi-agent AI system that reads your resume, researches live job market requirements, calculates how well you match a role, and delivers a prioritized action plan — all in one command.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)
![Google ADK](https://img.shields.io/badge/Google%20ADK-Latest-4285F4?style=flat&logo=google&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-2.0%20Flash-orange?style=flat&logo=google&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat)

---

## The Problem

Most job seekers send out the same resume to every job posting and wonder why they never hear back. The reality is that modern hiring pipelines use ATS (Applicant Tracking Systems) that filter resumes before a human ever reads them — purely based on keyword matching.

Without knowing:
- Which keywords are missing from your resume
- What skills the market currently demands for your target role
- How your profile stacks up against real job descriptions

...you're applying blind.

## What This Does

Smart Resume Analyzer automates the entire evaluation pipeline. You give it your resume PDF and a job title. It does the rest.

**What happens under the hood:**

1. **Parses your resume** — Extracts all text, identifies which sections exist (Education, Experience, Skills, etc.), and pulls out your top keywords and technologies
2. **Researches the job market live** — Uses Google Search to find what companies are actually hiring for in your target role right now, not from outdated training data
3. **Calculates your match score** — Runs a keyword gap analysis between your resume and real job requirements, producing a percentage score with a full breakdown of what you have vs. what you're missing
4. **Generates an actionable report** — Saves a structured Markdown report to disk with your match score, critical gaps, strengths, and a prioritized list of exactly what to add to your resume

---

## Agent Architecture

The system uses a **sequential multi-agent pipeline** built on Google ADK. A root orchestrator delegates to 4 specialized sub-agents, each owning a distinct part of the workflow.

```
┌─────────────────────────────────────────────────────────┐
│                    User Input                           │
│         (resume path + target job title)                │
└────────────────────────┬────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│              Orchestrator Agent                         │
│         resume_analyzer_orchestrator                    │
│   Manages pipeline, routes tasks, compiles results      │
└──┬──────────────┬──────────────┬───────────────┬────────┘
   │              │              │               │
   ▼              ▼              ▼               ▼
┌──────┐     ┌────────┐    ┌─────────┐    ┌──────────┐
│  1   │     │   2    │    │    3    │    │    4     │
│Resume│────▶│  Job   │───▶│  Gap   │───▶│ Report   │
│Parser│     │Researcher   │Analyzer│    │Generator │
└──────┘     └────────┘    └─────────┘    └──────────┘
```

| Agent | Responsibility | Tools Used |
|---|---|---|
| **Orchestrator** | Coordinates full pipeline | — |
| **Resume Parser** | PDF extraction, structure analysis, keyword mining | `extract_pdf_text`, `extract_keywords`, `get_resume_sections` |
| **Job Researcher** | Live job market intelligence via Google | `google_search` (built-in ADK tool) |
| **Gap Analyzer** | Match scoring, gap identification, recommendations | `calculate_match_score` |
| **Report Generator** | Formats and saves final report to disk | `generate_markdown_report` |

---

## Custom Tools

| Tool | What It Does |
|---|---|
| `extract_pdf_text(filepath)` | Reads a resume PDF and returns all extracted text |
| `extract_keywords(text, top_n)` | Pulls the most relevant keywords, filters noise and stop words |
| `get_resume_sections(text)` | Scans for standard sections and flags anything missing |
| `calculate_match_score(resume, job_desc)` | Keyword intersection analysis — returns score, matched, and missing terms |
| `generate_markdown_report(content, filename)` | Writes the full analysis as a timestamped `.md` file to disk |

---

## Prerequisites

- Python 3.10 or higher
- [uv](https://github.com/astral-sh/uv) package manager (recommended) or pip
- A Google AI Studio API key — get one free at [aistudio.google.com/apikey](https://aistudio.google.com/apikey)

---

## Setup

**1. Clone the repository**

```bash
git clone https://github.com/your-username/smart-resume-analyzer.git
cd smart-resume-analyzer
```

**2. Create a virtual environment**

```bash
uv venv .venv

# Activate — Windows
.venv\Scripts\activate

# Activate — macOS / Linux
source .venv/bin/activate
```

**3. Install dependencies**

```bash
uv pip install -r requirements.txt
```

**4. Add your API key**

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_api_key_here
```

> Your `.env` is already in `.gitignore`. Never commit it.

---

## Running the Analyzer

Always run from the **project root directory**, not from inside `resume_analyzer/`.

**Interactive CLI**

```bash
adk run resume_analyzer
```

**Browser UI**

```bash
adk web
```

Then open [http://localhost:8000](http://localhost:8000) in your browser.

---

## Usage

Once the agent is running, send a single message with your resume path and target job:

```
Analyze my resume at C:\Users\daksh\Downloads\MyResume.pdf for a penetration testing role
```

The agent handles everything from there. No follow-up prompts needed. When complete, you will see a summary in the terminal and a full report saved to the `output/` directory.

---

## Sample Output

```
════════════════════════════════════════
   SMART RESUME ANALYSIS — COMPLETE
════════════════════════════════════════

Candidate   : Daksh Rajoriya
Target Role : Penetration Tester
Match Score : 67.4%  →  Moderate Match

CRITICAL GAPS (fix these first)
  ✗ OSCP / CEH certification not mentioned
  ✗ No cloud security experience (AWS / Azure)
  ✗ Active Directory attack techniques absent
  ✗ No formal vulnerability assessment methodology
  ✗ Report writing / documentation skills not highlighted

YOUR STRENGTHS
  ✓ Strong toolset — Metasploit, Burp Suite, Nmap, BloodHound
  ✓ Real malware development experience (C++ RAT, DLL side-loading)
  ✓ HackTheBox Global Rank 574, rarity badge 0.52%
  ✓ Hands-on IDS/IPS experience with Snort2
  ✓ Active CTF performer with proven exploit development

Full report saved → output/resume_analysis_report_20260224_215900.md
```

---

## Project Structure

```
smart-resume-analyzer/
│
├── resume_analyzer/
│   ├── __init__.py
│   ├── agent.py                  # Root orchestrator
│   │
│   ├── sub_agents/
│   │   ├── __init__.py
│   │   ├── resume_parser.py      # Sub-agent 1 — PDF parsing
│   │   ├── job_researcher.py     # Sub-agent 2 — Google Search
│   │   ├── gap_analyzer.py       # Sub-agent 3 — Match scoring
│   │   └── report_generator.py  # Sub-agent 4 — Report writing
│   │
│   └── tools/
│       ├── __init__.py
│       ├── pdf_tools.py          # extract_pdf_text, extract_keywords
│       ├── analysis_tools.py     # calculate_match_score, get_resume_sections
│       └── report_tools.py      # generate_markdown_report
│
├── output/                       # Generated reports saved here
├── .env                          # API key — never commit this
├── .gitignore
├── requirements.txt
└── ProblemStatement.md
```

---

## Dependencies

```
google-adk
google-genai
python-dotenv
pdfplumber
```

---

## Notes

- The job research step uses live Google Search, so results reflect current market demand — not outdated training data
- Match scores are keyword-based and are best used as a directional signal, not an absolute measure
- Reports are timestamped and non-destructive — running multiple analyses will never overwrite previous ones
- Works with any job title and any standard PDF resume

---

## Author

**Daksh Rajoriya**  
B.Tech Computer Science Engineering  
Indian Institute of Information Technology, Una

[GitHub](https://github.com/your-username) &nbsp;·&nbsp; [LinkedIn](https://linkedin.com/in/your-profile) &nbsp;·&nbsp; [HackTheBox](https://app.hackthebox.com/profile/your-id)