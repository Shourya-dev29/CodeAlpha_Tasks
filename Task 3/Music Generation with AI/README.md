# Melody Lab / Music Generation

Task 3 · PyTorch LSTM MIDI generator.

![Project interface](assets/screenshot.png)

## Getting started

Python 3.10 or 3.11 recommended. Create a separate virtual environment for each project.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python music.py --epochs 12 --length 64 --temperature 0.8
```

The included dataset contains 32 original algorithmically composed MIDI study melodies. Each note-on event becomes a token; the model predicts the next token from the previous 12. To use your own licensed MIDI collection, run `python music.py --dataset path/to/midi`. Output contains `model.pt`, `melody.mid`, `melody.wav`, and `run.json`. Open `index.html` to listen to the included actual generated sample. Fixed eighth-note duration and monophonic output; no genre/generalization claim. Training loss decreased from 2.7872 to 0.2577 over 12 epochs; not a validation metric.

## Files

- `index.html` — interface or demo viewer
- `requirements.txt` — Python dependencies
- `assets/` — actual project screenshots and sample outputs

## Internship

CodeAlpha Artificial Intelligence internship, task 3. Review and understand the implementation before submitting.

### Reuse the trained sample checkpoint

```bash
python music.py --checkpoint assets/model.pt --length 64 --seed 42
```

![Training loss](assets/loss.png)

![Generated notes](assets/piano-roll.png)
