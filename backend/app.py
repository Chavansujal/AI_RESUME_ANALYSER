from flask import Flask, request, jsonify
from flask_cors import CORS
from bson.json_util import dumps
import os

from resume_analyzer import (
    extract_text_from_pdf,
    clean_text,
    calculate_similarity,
    missing_keywords,
    interview_prediction
)

from database import collection

base_dir = os.path.abspath(os.path.dirname(__file__))
frontend_dir = os.path.join(base_dir, "..", "frontend")

app = Flask(
    __name__, static_folder=frontend_dir, static_url_path=""
)

CORS(app)

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def bsonify(data):
    return app.response_class(dumps(data), mimetype="application/json")


@app.route("/analyze", methods=["POST"])
def analyze_resume():

    try:

        if "resume" not in request.files or request.files["resume"].filename == "":
            return jsonify({"error": "Resume file is required."}), 400

        resume = request.files["resume"]
        job_description = request.form.get("job_description", "").strip()

        if not job_description:
            return jsonify({"error": "Job description is required."}), 400

        resume_path = os.path.join(UPLOAD_FOLDER, resume.filename)

        resume.save(resume_path)

        resume_text = extract_text_from_pdf(resume_path)

        cleaned_resume = clean_text(resume_text)

        cleaned_jd = clean_text(job_description)

        score = calculate_similarity(cleaned_resume, cleaned_jd)

        missing = missing_keywords(cleaned_resume, cleaned_jd)

        prediction = interview_prediction(score)

        suggestions = []

        if score < 70:
            suggestions.append("Add more relevant technical keywords.")

        if len(missing) > 0:
            suggestions.append("Include missing skills from job description.")

        data = {
            "ats_score": score,
            "missing_keywords": missing,
            "interview_prediction": prediction,
            "suggestions": suggestions
        }

        try:
            collection.insert_one(data)
        except Exception:
            pass

        return bsonify(data)

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500


@app.route("/")
def index():
    return app.send_static_file("index.html")


if __name__ == "__main__":
    app.run(
        debug=True,
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )