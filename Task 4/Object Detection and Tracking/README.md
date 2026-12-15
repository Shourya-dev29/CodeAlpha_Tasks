# TrackVision / Object Detection and Tracking

Task 4 · YOLO, OpenCV and SORT-style multi-object tracking.

![Project interface](assets/screenshot.png)

## Getting started

Python 3.10 or 3.11 recommended. Create a separate virtual environment for each project.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python detect.py --source 0
```

Use `python detect.py --source video.mp4 --output outputs/tracked.mp4` for a recording or `--headless` to suppress the preview window. First run downloads `yolo11n.pt` (internet needed); press Q to exit. SORT-style tracker uses a Kalman filter, IoU matching and Hungarian assignment with class gating. Run `python demo.py` to reproduce the synthetic tracking test. Open `index.html` for the actual animated tracker test. YOLO inference and webcam capture were not verified here; the synthetic test verifies only the tracker. For licensing, see [Ultralytics](https://github.com/ultralytics/ultralytics).

## Files

- `index.html` — interface or demo viewer
- `requirements.txt` — Python dependencies
- `assets/` — actual project screenshots and sample outputs

## Internship

CodeAlpha Artificial Intelligence internship, task 4. Review and understand the implementation before submitting.

### Tracker test

![Actual animated synthetic test](assets/tracking-test.gif)
