import os
import textwrap
from io import BytesIO

from dotenv import load_dotenv
from flask import Flask, render_template, request, send_file
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from werkzeug.utils import secure_filename

from ai.analyzer import analyze_resume
from utils.pdf_reader import extract_text_from_pdf


load_dotenv()

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename):
    # This checks if the uploaded file has a PDF extension.
    return "." in filename and filename.rsplit(".", 1)[1].lower() == "pdf"


def save_uploaded_file(file):
    # secure_filename makes the file name safer before saving it.
    filename = secure_filename(file.filename)
    file_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(file_path)
    return file_path


def make_response_pdf(ai_response):
    # This creates a simple PDF in memory, so no extra output file is needed.
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=letter)

    page_width, page_height = letter
    left_margin = 72
    top_margin = 72
    line_height = 15
    y = page_height - top_margin

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(left_margin, y, "AI Resume Analysis")
    y -= 30

    pdf.setFont("Helvetica", 11)

    for paragraph in ai_response.splitlines():
        if paragraph.strip() == "":
            y -= line_height
            continue

        wrapped_lines = textwrap.wrap(paragraph, width=85)

        for line in wrapped_lines:
            if y < 72:
                pdf.showPage()
                pdf.setFont("Helvetica", 11)
                y = page_height - top_margin

            pdf.drawString(left_margin, y, line)
            y -= line_height

    pdf.save()
    buffer.seek(0)
    return buffer


@app.route("/")
def index():
    # This route shows the upload page.
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    # This route receives the resume, extracts text, and asks the AI helper.
    if "resume" not in request.files:
        return render_template("index.html", error="No file selected")

    file = request.files["resume"]

    if file.filename == "":
        return render_template("index.html", error="No file selected")

    if not allowed_file(file.filename):
        return render_template("index.html", error="Invalid PDF")

    file_path = save_uploaded_file(file)

    try:
        resume_text = extract_text_from_pdf(file_path)

        if resume_text is None:
            return render_template("index.html", error="Invalid PDF")

        if resume_text.strip() == "":
            return render_template("index.html", error="Invalid PDF")

        result = analyze_resume(resume_text)

        return render_template(
            "result.html",
            resume_text=resume_text,
            sections=result["sections"],
            ai_response=result["ai_response"],
        )
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)


@app.route("/download", methods=["POST"])
def download():
    # This route downloads the AI response as a PDF file.
    ai_response = request.form.get("ai_response", "").strip()

    if ai_response == "":
        ai_response = "No AI response available."

    pdf_buffer = make_response_pdf(ai_response)

    return send_file(
        pdf_buffer,
        mimetype="application/pdf",
        as_attachment=True,
        download_name="resume_analysis.pdf",
    )


if __name__ == "__main__":
    app.run(debug=True)
