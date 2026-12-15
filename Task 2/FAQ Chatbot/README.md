# Ask Alpha / FAQ Chatbot

Task 2 · NLP, TF-IDF and cosine similarity.

![Project interface](assets/screenshot.png)

## Getting started

Python 3.10 or 3.11 recommended. Create a separate virtual environment for each project.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py --port 8002
```

Open http://127.0.0.1:8002. The FAQ dataset is paraphrased from the supplied CodeAlpha AI internship instructions. NLTK regular-expression tokenization requires no corpus downloads. Questions are compared with TF-IDF vectors and cosine similarity; below 0.25 the bot returns a fallback. This is a closed-domain FAQ assistant, not a generative chatbot. Edit `faqs.json` to add questions.

## Files

- `index.html` — interface or demo viewer
- `requirements.txt` — Python dependencies
- `assets/` — actual project screenshots and sample outputs

## Internship

CodeAlpha Artificial Intelligence internship, task 2. Review and understand the implementation before submitting.
