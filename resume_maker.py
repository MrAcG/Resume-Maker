import json
import os
from pathlib import Path

from google import genai
from docx import Document
from docxtpl import DocxTemplate
from docx2pdf import convert

DIR = Path(__file__).parent

if (env := DIR / ".env").exists():
    for line in env.read_text().splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"'))

resume = "\n".join(p.text for p in Document(DIR / "original resume.docx").paragraphs if p.text.strip())
prompt = (
    (DIR / "prompts.txt").read_text()
    + "\n\nJOB DESCRIPTION:\n"
    + (DIR / "job_description.txt").read_text(errors="ignore")
    + "\n\nORIGINAL RESUME:\n"
    + resume
)

client = genai.Client()

data = json.loads(client.models.generate_content(
    model="gemini-3.1-flash-lite",
    contents=prompt,
    config={"response_mime_type": "application/json"},
).text)

(DIR / "resume.json").write_text(json.dumps(data, indent=2))

docx = DIR / "output_resume.docx"
doc = DocxTemplate(str(DIR / "template.docx"))
doc.render(data)
doc.save(str(docx))

pdf = Path.home() / "Desktop" / "Tailored Resume.pdf"
convert(str(docx), str(pdf))
docx.unlink()
print(f"Done -> {pdf}")