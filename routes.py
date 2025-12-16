from flask import Blueprint, render_template, request, send_file
from .pdf_tools import merge_pdfs
from PyPDF2 import PdfReader
from .ai_tools import summarize_text

main = Blueprint("main", __name__)

@main.route("/")
def index():
    return render_template("index.html")

@main.route("/merge", methods=["POST"])
def merge():
    files = request.files.getlist("pdfs")
    output = merge_pdfs(files)
    return send_file(output, download_name="merged.pdf", as_attachment=True)

@main.route("/ai", methods=["POST"])
def ai():
    pdf = request.files["pdf"]
    reader = PdfReader(pdf)
    text = "".join([p.extract_text() or "" for p in reader.pages])

    summary = summarize_text(text)
    if not summary:
        return "AI service unavailable", 503

    return summary