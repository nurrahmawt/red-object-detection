# 🟥 Red Color Detector – UTS Computer Vision

This project detects **red objects in a live webcam feed** using Python, OpenCV, and HSV color thresholding.

## Features

- Captures live video from your default camera
- Detects red color using two HSV ranges
- Reduces noise with morphological operations
- Shows three windows in real time:
	- `Original`
	- `Red Mask`
	- `Red Detection`

## Requirements

- Python 3.8+
- Webcam
- Packages:
	- `opencv-python`
	- `numpy`

## Installation

From the project folder, run:

```bash
pip install opencv-python numpy
```

## How to Run

```bash
python detect_red.py
```

## Controls

- Press `q` to quit the program.

## How It Works

1. Reads frames from the webcam.
2. Converts each frame from BGR to HSV.
3. Applies two HSV masks to cover red at both ends of the hue range.
4. Combines masks and removes noise using open + dilate operations.
5. Displays the detected red regions.

## Troubleshooting

- **Camera not opening**: make sure no other app is using the webcam.
- **No red detected**: improve lighting or adjust HSV thresholds in `detect_red.py`.
- **Wrong Python/pip**: use `python -m pip install opencv-python numpy`.