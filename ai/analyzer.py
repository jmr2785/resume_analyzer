from ai.llm import generate_response


def build_prompt(resume_text):
    return f"""
You are an expert ATS Resume Analyzer and Technical Recruiter.

Your task is to analyze the resume below.

DO NOT repeat or copy any part of the resume.

DO NOT continue the resume.

Return ONLY the analysis.

Return your answer using exactly this format:

Professional Summary
<3-5 sentence summary>

Skills
- Skill 1
- Skill 2
- Skill 3

Strengths
- Point 1
- Point 2
- Point 3

Weaknesses
- Point 1
- Point 2
- Point 3

Suggestions
- Point 1
- Point 2
- Point 3

Resume starts below.

====================

{resume_text}

====================

Begin your analysis now.
"""

def split_ai_response(ai_response):

    sections = {
        "ats_score": "",
        "summary": "",
        "skills": "",
        "strengths": "",
        "weaknesses": "",
        "missing_keywords": "",
        "suggestions": "",
    }

    heading_map = {
        "ats score": "ats_score",
        "professional summary": "summary",
        "resume summary": "summary",
        "summary": "summary",
        "skills": "skills",
        "skills found": "skills",
        "strengths": "strengths",
        "weaknesses": "weaknesses",
        "missing keywords": "missing_keywords",
        "suggestions": "suggestions",
    }

    current = None

    for line in ai_response.splitlines():

        text = line.strip()

        if not text:
            continue

        heading = text.lower().replace(":", "")

        if heading in heading_map:
            current = heading_map[heading]
            continue

        if current:
            sections[current] += text + "\n"

    for key in sections:

        sections[key] = sections[key].strip()

        if sections[key] == "":
            sections[key] = "No information available."

    return sections


def analyze_resume(resume_text):

    prompt = build_prompt(resume_text)

    ai_response = generate_response(prompt)

    print("\n========== RAW AI RESPONSE ==========\n")
    print(ai_response)
    print("\n=====================================\n")

    sections = split_ai_response(ai_response)

    return {
        "prompt": prompt,
        "ai_response": ai_response,
        "sections": sections,
    }