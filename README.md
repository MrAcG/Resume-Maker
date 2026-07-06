# Resume Maker

Tailor your resume to a job description using Google Gemini, then generate a formatted PDF from a Word template.

## Prerequisites

- Python 3.10+
- [Microsoft Word](https://www.microsoft.com/microsoft-365/word) (required for PDF conversion on Windows)
- A [Gemini API key](https://aistudio.google.com/apikey)

## Setup

1. **Clone the repo** and open the project folder.


2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Configure your API key**:

   ```bash
   copy .env.example .env
   ```

   Open `.env` and replace `your_gemini_api_key_here` with your Gemini API key.

4. **Set up your resume files** (these stay local and are not committed to git):

   - Copy `template.example.docx` to `template.docx`, then edit it with your name, contact info, work history headers, and education.
   - Add your current resume as `original resume.docx`. This is the source content Gemini rewrites from.

   Keep the `{{...}}` placeholders in `template.docx` — the script fills those in automatically.

5. **Customize placeholders for your resume** (required before first run):

   The repo ships with generic placeholders so no personal data is committed. Update these locally:

   - **`resume_maker.py`** — change the PDF output filename on the last line (default: `Tailored Resume.pdf` on your Desktop).
   - **`prompts.txt`** — replace `[YOUR PREVIOUS BACKGROUND]` with your career context, and update the JSON key labels (e.g. `Job Title, Company Name`) to match the roles and projects in your `template.docx`.

## Usage

1. Paste the target job posting into `job_description.txt`.

2. Optionally edit `prompts.txt` to adjust rewriting rules or bullet key mappings.

3. Run the script:

   ```bash
   python resume_maker.py
   ```

4. The script will:
   - Send your resume and job description to Gemini
   - Save the tailored content to `resume.json`
   - Render `template.docx` with the new content
   - Convert the result to a PDF on your Desktop

## Project files

| File | Purpose |
|------|---------|
| `resume_maker.py` | Main script |
| `prompts.txt` | Instructions sent to Gemini for rewriting your resume |
| `job_description.txt` | Job posting to tailor the resume for |
| `resume.json` | Generated resume content (JSON keys map to template placeholders) |
| `template.example.docx` | Sample Word template with generic placeholders |
| `template.docx` | Your personal template (create locally from the example) |
| `original resume.docx` | Your source resume (create locally) |
| `.env` | API keys (create locally from `.env.example`) |

## Notes

- Do not commit `.env`, `template.docx`, or `original resume.docx` — they contain personal or secret data.
- `prompts.txt` and the PDF filename in `resume_maker.py` use generic placeholders in the repo. Customize them locally; do not commit your personal versions if pushing to a public remote.