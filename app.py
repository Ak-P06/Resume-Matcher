# app.py
from flask import Flask, render_template, request
import os
from model.matcher import match_resume_to_job  

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        # 1️⃣ Get uploaded resume
        resume_file = request.files.get("resume")
        if not resume_file:
            return render_template("index.html", result={"error": "Please upload a resume."})

        # Save resume temporarily
        upload_dir = "uploads"
        os.makedirs(upload_dir, exist_ok=True)
        resume_path = os.path.join(upload_dir, resume_file.filename)
        resume_file.save(resume_path)

        # 2️⃣ Get job description input (file or pasted text)
        job_file = request.files.get("job_file")
        job_text_area = request.form.get("job_text")

        try:
            if job_file and job_file.filename != '':
                # Use uploaded JD file
                job_input = os.path.join(upload_dir, job_file.filename)
                job_file.save(job_input)
                match_percentage, missing_skills = match_resume_to_job(resume_path, job_input, job_is_text=False)
            elif job_text_area and job_text_area.strip() != '':
                # Use pasted JD text
                job_input = job_text_area
                match_percentage, missing_skills = match_resume_to_job(resume_path, job_input, job_is_text=True)
            else:
                # No JD provided
                match_percentage, missing_skills = 0, []

            result = {
                "match": round(match_percentage, 2),
                "missing": ", ".join(missing_skills) if missing_skills else "None"
            }

        finally:
            # Cleanup uploaded files
            os.remove(resume_path)
            if job_file and job_file.filename != '':
                os.remove(job_input)

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
