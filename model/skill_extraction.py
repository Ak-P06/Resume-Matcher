# skill_extraction.py
import json
import re,os


# Get the directory where this file is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Build the correct path to skills.json
SKILLS_PATH = os.path.join(BASE_DIR, "..", "data", "Skills", "skills.json")

# Load JSON once
with open(SKILLS_PATH, "r", encoding="utf-8") as f:
    data = json.load(f)

# 🔹 Extract all skill names once
skills = [item["name"].lower() for item in data.get("data", []) if "name" in item]

# 🔹 Add your custom list
CUSTOM_SKILLS = [
    "sql", "excel", "communication", "python", "linux", 
    "data analysis", "machine learning"
]
skills += CUSTOM_SKILLS

# 🔹 Remove duplicates
skills = list(set(skills))


def extract_skill(text):
    """Extract skills present in the given text."""
    text = text.lower()
    found = []

    for s in skills:
        pattern = r"\b" + re.escape(s) + r"\b"
        if re.search(pattern, text):
            found.append(s)

    return found
