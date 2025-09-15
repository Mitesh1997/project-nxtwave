# crew.py - Recruitment crew with 8 agents

from utils import parse_job_description, parse_resume, match_skills, score_experience, score_education

class RecruitmentCrew:
    def __init__(self, job_description: str, resumes: dict):
        self.job_description = job_description
        self.resumes = resumes

    def run(self):
        # 1. Input Agent
        jd_text = self.job_description

        # 2. JD Breakdown Agent
        jd_requirements = parse_job_description(jd_text)

        results = []
        for name, resume_text in self.resumes.items():
            # 3. Resume Parser Agent
            resume_data = parse_resume(resume_text)

            # 4. Skill Matcher Agent
            skill_score, matched_skills = match_skills(resume_data["skills"], jd_requirements["skills"])

            # 5. Experience Evaluator Agent
            exp_score = score_experience(resume_data["experience"], jd_requirements["experience"])

            # 6. Education Evaluator Agent
            edu_score = score_education(resume_data["education"], jd_requirements["education"])

            # 7. Ranking Agent
            total_score = skill_score + exp_score + edu_score

            results.append({
                "name": name,
                "score": total_score,
                "skills": matched_skills,
                "experience": resume_data["experience"],
                "education": resume_data["education"]
            })

        # 8. Supervisor Agent → sort candidates by score
        results = sorted(results, key=lambda x: x["score"], reverse=True)
        return results
