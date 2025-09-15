# utils.py - helper functions for recruitment assistant

import os
import re

def load_job_description(filepath: str) -> str:
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Job description not found: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()

def load_resumes(folder: str) -> dict:
    if not os.path.exists(folder):
        raise FileNotFoundError(f"Resumes folder not found: {folder}")
    resumes = {}
    for file in os.listdir(folder):
        if file.endswith(".txt"):
            path = os.path.join(folder, file)
            with open(path, "r", encoding="utf-8") as f:
                resumes[file.replace(".txt", "")] = f.read()
    return resumes

def create_output_directory():
    if not os.path.exists("output"):
        os.makedirs("output")

# --- Simple parsing and scoring ---

def parse_job_description(text: str) -> dict:
    skills = re.findall(r"\b(Python|Java|SQL|Excel|ML|AI|Django|React|AWS)\b", text, re.I)
    return {
        "skills": list(set([s.lower() for s in skills])),
        "experience": "2 years" if "2 years" in text else "",
        "education": "bachelor" if "bachelor" in text.lower() else "any"
    }

def parse_resume(text: str) -> dict:
    skills = re.findall(r"\b(Python|Java|SQL|Excel|ML|AI|Django|React|AWS)\b", text, re.I)
    exp = re.findall(r"(\d+)\s+years", text)
    edu = "bachelor" if "bachelor" in text.lower() else "master" if "master" in text.lower() else "unknown"
    return {
        "skills": list(set([s.lower() for s in skills])),
        "experience": exp[0] + " years" if exp else "0 years",
        "education": edu
    }

def match_skills(candidate_skills, required_skills):
    matched = [s for s in candidate_skills if s in required_skills]
    return len(matched) * 10, matched

def score_experience(candidate_exp, required_exp):
    try:
        cand_years = int(candidate_exp.split()[0])
        req_years = int(required_exp.split()[0]) if required_exp else 0
        return 15 if cand_years >= req_years else 5
    except:
        return 0

def score_education(candidate_edu, required_edu):
    if required_edu == "any":
        return 10
    if candidate_edu == required_edu:
        return 15
    return 5
