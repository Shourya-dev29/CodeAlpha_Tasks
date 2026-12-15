# Lingua / Language Translation Tool

Task 1 · API-powered multilingual translation.

![Project interface](assets/screenshot.png)

## Getting started

Python 3.10 or 3.11 recommended. Create a separate virtual environment for each project.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py --port 8001
```

Open http://127.0.0.1:8001. Choose MyMemory (no key, quota applies) or Microsoft Translator (set `AZURE_TRANSLATOR_KEY` and optionally `AZURE_TRANSLATOR_REGION` in your shell). Choose offline sample to try the preloaded phrase. Supports copy and browser text-to-speech. MyMemory accepts up to 500 UTF-8 bytes per request. Live requests send input to the external provider; do not submit sensitive text. API credentials are never committed. [MyMemory API](https://mymemory.translated.net/doc/spec.php).

## Files

- `index.html` — interface or demo viewer
- `requirements.txt` — Python dependencies
- `assets/` — actual project screenshots and sample outputs

## Internship

CodeAlpha Artificial Intelligence internship, task 1. Review and understand the implementation before submitting.
