#!/usr/bin/env python3
# main.py - entry point for Intelligent Recruitment Assistant

import sys
import os
from datetime import datetime

# Add recruitment_assistant folder to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), "recruitment_assistant"))

from crew import RecruitmentCrew
from utils import load_resumes, load_job_description, create_output_directory

def print_banner():
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║        🤖 INTELLIGENT RECRUITMENT ASSISTANT (8 Agents)       ║
    ║   Screen resumes & rank candidates using AI + rules engine   ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def main():
    print_banner()

    job_file = input("📄 Enter path to job description file (txt): ").strip()
    jd = load_job_description(job_file)

    resumes_path = input("📂 Enter folder containing candidate resumes (txt files): ").strip()
    resumes = load_resumes(resumes_path)

    crew = RecruitmentCrew(job_description=jd, resumes=resumes)
    results = crew.run()

    create_output_directory()
    timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    out_file = f"output/ranking_{timestamp}.md"

    with open(out_file, "w", encoding="utf-8") as f:
        f.write("# 🏆 Candidate Ranking Report\n\n")
        for i, r in enumerate(results, start=1):
            f.write(f"**{i}. {r['name']}** (Score: {r['score']})\n")
            f.write(f"- Skills: {r['skills']}\n")
            f.write(f"- Experience: {r['experience']}\n")
            f.write(f"- Education: {r['education']}\n\n")

    print(f"\n✅ Candidate ranking saved in: {out_file}")

if __name__ == "__main__":
    main()
