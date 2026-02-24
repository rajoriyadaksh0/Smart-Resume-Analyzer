# Problem Statement: Smart Resume Analyzer

## Overview
Job seekers often submit resumes without knowing how well they match a specific 
job posting. This leads to low interview call rates and missed opportunities.

## Problem
There is no easy, automated way for a candidate to:
1. Parse and understand their own resume's content and structure
2. Research what skills and qualifications the market currently demands for a role
3. Quantitatively measure how well their resume matches a job description
4. Get a prioritized, actionable improvement plan

## Solution
A multi-agent AI system that:
- Parses resume PDFs to extract skills, experience, and keywords
- Researches live job market requirements using Google Search
- Calculates a keyword match score between the resume and job requirements
- Generates a complete, formatted Markdown report with specific action items

## Agents
- **Root Agent (Orchestrator):** Coordinates the sequential workflow
- **Resume Parser Agent:** Extracts and structures resume content
- **Job Research Agent:** Uses Google Search to find current market requirements  
- **Gap Analysis Agent:** Computes match scores and identifies gaps
- **Report Generator Agent:** Compiles findings into a saved Markdown report

## Success Criteria
- Match score calculated and displayed
- At least 5 missing keywords identified
- Actionable report saved to disk
- Full pipeline runs end-to-end without manual intervention