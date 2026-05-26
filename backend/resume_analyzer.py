import PyPDF2
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def extract_text_from_pdf(pdf_path):

    text = ""

    with open(pdf_path, "rb") as file:

        reader = PyPDF2.PdfReader(file)

        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text

    return text


def clean_text(text):

    text = text.lower()

    text = re.sub(r"[^a-zA-Z0-9 ]", "", text)

    return text


def calculate_similarity(resume_text, job_description):

    if not resume_text.strip() or not job_description.strip():
        return 0.0

    documents = [resume_text, job_description]

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])

    return round(similarity[0][0] * 100, 2)


def missing_keywords(resume_text, job_description):

    resume_words = set(resume_text.split())

    jd_words = set(job_description.split())

    missing = jd_words - resume_words

    return list(missing)[:20]


def interview_prediction(score):

    if score >= 80:
        return "High Chance"

    elif score >= 60:
        return "Moderate Chance"

    else:
        return "Low Chance"