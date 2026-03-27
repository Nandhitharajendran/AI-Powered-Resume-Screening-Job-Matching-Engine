import pdfminer.high_level
import docx
import tempfile


async def parse_resume_file(file):

    suffix = file.filename.split(".")[-1]

    with tempfile.NamedTemporaryFile(delete=False, suffix="."+suffix) as temp:

        content = await file.read()
        temp.write(content)
        temp_path = temp.name

    if suffix == "pdf":
        text = pdfminer.high_level.extract_text(temp_path)

    elif suffix == "docx":
        doc = docx.Document(temp_path)
        text = "\n".join([p.text for p in doc.paragraphs])

    else:
        raise Exception("Unsupported file format")

    return text