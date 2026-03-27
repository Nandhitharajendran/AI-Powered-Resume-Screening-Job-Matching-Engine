import json
import datetime

FILE_PATH = "app/logs/match_results.json"


def save_match(resume_text, job_text, result):

    data = {
        "timestamp": str(datetime.datetime.now()),
        "resume": resume_text[:100],
        "job": job_text[:100],
        "match_score": result["match_score"],
        "matched_skills": result["matched_skills"],
        "missing_skills": result["missing_skills"]
    }

    try:
        with open(FILE_PATH, "r") as f:
            logs = json.load(f)
    except:
        logs = []

    logs.append(data)

    with open(FILE_PATH, "w") as f:
        json.dump(logs, f, indent=4)