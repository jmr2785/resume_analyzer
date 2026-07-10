# AI Resume Analyzer using IBM Granite

This is a simple Flask web application for a student internship project. It lets a user upload a PDF resume, extracts the text, builds a prompt, sends the prompt to a placeholder IBM Granite function, displays the response, and downloads the response as a PDF.

IBM Granite API integration is intentionally left as a placeholder.

The integration will be completed after obtaining IBM Granite API credentials from IBM SkillsBuild / Edunet.

## Installation

1. Open the project folder:

```bash
cd resume_analyzer
```

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the virtual environment:

```bash
source venv/bin/activate
```

On Windows, use:

```bash
venv\Scripts\activate
```

4. Install the required packages:

```bash
pip install -r requirements.txt
```

## Running

Run the Flask application with:

```bash
python app.py
```

Then open this URL in your browser:

```text
http://127.0.0.1:5000
```

## Folder Structure

```text
resume_analyzer/
    app.py
    requirements.txt
    README.md
    uploads/
    templates/
        index.html
        result.html
    static/
        style.css
    utils/
        pdf_reader.py
    ai/
        analyzer.py
        llm.py
```

## How It Works

1. The user uploads a PDF resume on the home page.
2. `utils/pdf_reader.py` extracts plain text from the PDF using pdfplumber.
3. `ai/analyzer.py` creates a resume analysis prompt.
4. `ai/llm.py` contains the `generate_response(prompt)` function.
5. The app displays the dummy AI response in simple Bootstrap cards.
6. The user can download the AI response as a PDF.

## IBM Granite Placeholder

The file `ai/llm.py` contains this function:

```python
def generate_response(prompt):
    """
    IBM Granite integration goes here.

    Replace this function with the IBM Granite API later.
    """
```

For now, this function returns a dummy response. The rest of the application calls only this function whenever AI output is needed.

## Future Work

- Add real IBM Granite API integration.
- Store previous analysis results.
- Improve skill detection.
- Support DOCX resumes.
- Add better resume scoring.
- Improve the PDF report design.
