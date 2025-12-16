from PyPDF2 import PdfMerger, PdfReader, PdfWriter
import io

def merge_pdfs(files):
    merger = PdfMerger()
    for f in files:
        merger.append(f)
    output = io.BytesIO()
    merger.write(output)
    output.seek(0)
    return output

def split_pdf(file):
    reader = PdfReader(file)
    outputs = []
    for page in reader.pages:
        writer = PdfWriter()
        writer.add_page(page)
        out = io.BytesIO()
        writer.write(out)
        out.seek(0)
        outputs.append(out)
    return outputs