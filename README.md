<div align="center">

<img src="assets/portfolio-banner.svg" alt="Artificial Intelligence internship portfolio banner" width="100%" />

# 🤖 Artificial Intelligence Internship Portfolio

![CodeAlpha](https://img.shields.io/badge/Internship-CodeAlpha-14b8a6?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white&style=for-the-badge)
![AI](https://img.shields.io/badge/Domain-Artificial%20Intelligence-6366f1?style=for-the-badge)
![Tasks](https://img.shields.io/badge/Projects-4-0f766e?style=for-the-badge)

A hands-on AI portfolio exploring multilingual translation, natural language processing, neural music generation and real-time computer vision.

[Tasks](#tasks-overview) • [Quick Start](#quick-start) • [Repository Structure](#repository-structure) • [Verification](#verification) • [Author](#author)

</div>

---

## ✨ Highlights

- Translation interface with multiple API providers, text-to-speech and copy controls.
- FAQ assistant using NLP preprocessing, TF-IDF and cosine similarity.
- LSTM trained on 32 original algorithmic MIDI melodies, with generated MIDI and WAV included.
- YOLO detection pipeline and SORT-style multi-object tracking with a reproducible synthetic demo.
- Actual project screenshots, per-task documentation and a self-contained portfolio preview.

## Tasks Overview

### Task 1 — Language Translation Tool

**Lingua** · API-powered multilingual translation

Enter text, choose languages, translate through MyMemory or Microsoft Translator, then copy or hear the result.

**Stack:** Python · REST API · JavaScript  
**Project:** [Source and README](Task%201/Language%20Translation%20Tool/README.md) · [Python entry point](Task%201/Language%20Translation%20Tool/app.py)

<img src="Task%201/Language%20Translation%20Tool/assets/screenshot.png" alt="Lingua actual interface screenshot" width="850" />

_Open the offline sample without an API key; live translation needs internet._

### Task 2 — FAQ Chatbot

**Ask Alpha** · Intent matching with TF-IDF and cosine similarity

Ask questions about the CodeAlpha internship and receive the closest FAQ answer, or a fallback for unknown topics.

**Stack:** Python · NLTK · scikit-learn  
**Project:** [Source and README](Task%202/FAQ%20Chatbot/README.md) · [Python entry point](Task%202/FAQ%20Chatbot/app.py)

<img src="Task%202/FAQ%20Chatbot/assets/screenshot.png" alt="Ask Alpha actual interface screenshot" width="850" />

_The FAQ dataset is editable and does not require a paid LLM._

### Task 3 — Music Generation with AI

**Melody Lab** · Next-note prediction with a trained LSTM

Train a next-note LSTM on MIDI sequences, then generate a new melody and export it as MIDI and WAV.

**Stack:** Python · PyTorch · MIDI  
**Project:** [Source and README](Task%203/Music%20Generation%20with%20AI/README.md) · [Python entry point](Task%203/Music%20Generation%20with%20AI/music.py)

<img src="Task%203/Music%20Generation%20with%20AI/assets/screenshot.png" alt="Melody Lab actual interface screenshot" width="850" />

_The bundled checkpoint and original training dataset are included._

[Generated MIDI](Task%203/Music%20Generation%20with%20AI/assets/melody.mid) · [Generated WAV](Task%203/Music%20Generation%20with%20AI/assets/melody.wav) · [Training loss plot](Task%203/Music%20Generation%20with%20AI/assets/loss.png) · [Piano roll](Task%203/Music%20Generation%20with%20AI/assets/piano-roll.png)

### Task 4 — Object Detection and Tracking

**TrackVision** · YOLO detection and SORT-style tracking

Run a YOLO detector on a webcam or video, assign persistent IDs and draw boxes around objects.

**Stack:** Python · OpenCV · SciPy  
**Project:** [Source and README](Task%204/Object%20Detection%20and%20Tracking/README.md) · [Python entry point](Task%204/Object%20Detection%20and%20Tracking/detect.py)

<img src="Task%204/Object%20Detection%20and%20Tracking/assets/screenshot.png" alt="TrackVision actual interface screenshot" width="850" />

_The included animation demonstrates tracking on synthetic detections, not live YOLO inference._

![Synthetic tracking test](Task%204/Object%20Detection%20and%20Tracking/assets/tracking-test.gif)

---

## Quick Start

Use Python 3.10 or 3.11 and a separate virtual environment per task. From the repository root, choose a task folder, create the environment and install its dependencies:

```powershell
cd "Task 1/Language Translation Tool"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py --port 8001
```

Open http://127.0.0.1:8001. For another task, return to the repository root and repeat the environment setup in the appropriate directory.

| Task | Folder | Command after setup |
| --- | --- | --- |
| 1 | `Task 1/Language Translation Tool` | `python app.py --port 8001` |
| 2 | `Task 2/FAQ Chatbot` | `python app.py --port 8002` |
| 3 | `Task 3/Music Generation with AI` | `python music.py --epochs 12 --length 64` |
| 4 | `Task 4/Object Detection and Tracking` | `python detect.py --source 0` |

Task 2 opens at http://127.0.0.1:8002. For Task 3, open `index.html` to hear the included sample or run `python music.py --checkpoint assets/model.pt --length 64 --seed 42`. For Task 4, run `python demo.py` to reproduce the synthetic tracker test; webcam inference requires an initial YOLO weights download. On macOS/Linux use `source .venv/bin/activate` instead of the PowerShell activation command.

## Repository Structure

```text
CodeAlpha_AI_Tasks/
├── Task 1/
│   └── Language Translation Tool/
│       ├── app.py, core.py, index.html
│       ├── requirements.txt, README.md
│       └── assets/
├── Task 2/
│   └── FAQ Chatbot/
│       ├── app.py, core.py, faqs.json, index.html
│       ├── requirements.txt, README.md
│       └── assets/
├── Task 3/
│   └── Music Generation with AI/
│       ├── music.py, index.html, requirements.txt, README.md
│       ├── dataset/ (32 MIDI files)
│       └── assets/ (model, audio, charts, screenshot)
├── Task 4/
│   └── Object Detection and Tracking/
│       ├── detect.py, tracker.py, demo.py, index.html
│       ├── requirements.txt, README.md
│       └── assets/ (screenshot, tracking animation)
├── Tasks/AI-Task-Brief.md
├── assets/portfolio-banner.svg
├── Preview.html
├── PUBLISH.ps1
└── README.md
```

## Verification

| Project | Verified in the earlier build | Remaining checks |
|---|---|---|
| Translation | Local offline sample and UI | Live API response |
| FAQ chatbot | Local service exact match and fallback | Broader FAQ coverage |
| Music generation | 12 epochs; training loss 2.7872 → 0.2577; generated MIDI/WAV | Held-out evaluation |
| Object tracking | 60-frame synthetic tracking test | Real YOLO inference and webcam capture |

The screenshots are from the actual project interfaces. Translation and FAQ examples use local service responses. The music model is an educational prototype, trained on a small original algorithmic dataset, not a general-purpose music model.

## Internship Submission

See [task brief](Tasks/AI-Task-Brief.md). The supplied instructions require `CodeAlpha_ProjectName` repositories and ask for two or three tasks. This combined repository is for portfolio presentation; publish individual task folders if required by the submission form. Review, run and understand the projects before recording your own LinkedIn explanation video or submitting them.

## Disclaimer

Educational prototypes. Translation providers receive submitted text; never enter sensitive data. Use object detection only on video you have permission to process. No facial recognition is included. Third-party libraries and model weights retain their own licenses; see their upstream documentation.

## Author

**Shourya** · [GitHub @Shourya-dev29](https://github.com/Shourya-dev29)
