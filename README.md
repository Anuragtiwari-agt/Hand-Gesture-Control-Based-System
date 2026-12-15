# Hand Gesture Control Based System

A real-time, touchless Human-Computer Interaction (HCI) system that translates webcam-captured hand gestures into automated keyboard controls using **OpenCV**, **MediaPipe Hands**, and **PyAutoGUI**.

> **Project Documentation:** A comprehensive 12-page academic thesis covering system architecture, mathematical landmark formulation, computer vision pipeline, performance analysis, and future enhancements is included in [`docs/Hand_Gesture_Control_Based_System_Thesis.pdf`](docs/Hand_Gesture_Control_Based_System_Thesis.pdf).

---

## Overview

The **Hand Gesture Control Based System** captures live video frames from a webcam, detects 21 three-dimensional hand landmarks per frame via Google MediaPipe, computes the number of extended fingers using normalized coordinate thresholds, and dispatches corresponding keyboard events (`Right`, `Left`, `Up`, `Down`, and `Space`) through PyAutoGUI. This enables hands-free control for media players, presentation slides, browser navigation, and lightweight games.

### Key Features
- **Real-Time Landmark Tracking:** Detects 21 hand keypoints at interactive frame rates using `mediapipe.solutions.hands` (`max_num_hands=1`).
- **Adaptive Palm-Scaled Thresholding:** Dynamically scales finger-extension thresholds relative to palm height (`landmark[0]` to `landmark[9]`).
- **Mirrored Visual Feedback:** Horizontally flips the camera feed (`cv2.flip(frm, 1)`) and overlays MediaPipe skeletal connections (`HAND_CONNECTIONS`) in an OpenCV preview window.
- **State-Change Triggering:** Prevents continuous key-repeat flooding while holding a steady gesture by tracking the previous finger count (`prev`).

---

## Gesture-to-Action Mapping

| Extended Fingers | Simulated Key | Common Use Cases |
| :---: | :---: | :--- |
| **0** (Fist) | *No Action* | Neutral reset state between identical gestures |
| **1** | `Right Arrow` (`right`) | Next slide, seek forward, move right |
| **2** | `Left Arrow` (`left`) | Previous slide, seek backward, move left |
| **3** | `Up Arrow` (`up`) | Increase volume, scroll up, jump |
| **4** | `Down Arrow` (`down`) | Decrease volume, scroll down, crouch |
| **5** (Open Palm) | `Space` (`space`) | Play/pause media, confirm, pause/resume |

---

## System Pipeline

```text
Webcam Frame (BGR)
   │
   ▼
Horizontal Flip (cv2.flip) ──► BGR-to-RGB Conversion
                                    │
                                    ▼
                        MediaPipe Hands Inference
                         (21 Normalized Landmarks)
                                    │
                                    ▼
                        count_fingers(hand_keyPoints)
                         ├─ Index, Middle, Ring, Pinky: Y-axis delta vs. palm threshold
                         └─ Thumb: X-axis delta (landmark[5].x - landmark[4].x > 0.06)
                                    │
                                    ▼
                        State Change & Timing Gate
                         (prev != cnt and elapsed > 0.002s)
                                    │
                                    ▼
                        PyAutoGUI Key Dispatch + OpenCV Overlay
```

### Landmark Reference Used in `count_fingers()`

| Finger | Base / Reference Landmark | Tip Landmark | Detection Rule |
| :--- | :---: | :---: | :--- |
| **Palm Scale** | `0` (Wrist) & `9` (Middle MCP) | — | `thresh = (y[0]*100 - y[9]*100) / 2` |
| **Index** | `5` (Index MCP) | `8` (Index Tip) | `(y[5]*100 - y[8]*100) > thresh` |
| **Middle** | `9` (Middle MCP) | `12` (Middle Tip) | `(y[9]*100 - y[12]*100) > thresh` |
| **Ring** | `13` (Ring MCP) | `16` (Ring Tip) | `(y[13]*100 - y[16]*100) > thresh` |
| **Pinky** | `17` (Pinky MCP) | `20` (Pinky Tip) | `(y[17]*100 - y[20]*100) > thresh` |
| **Thumb** | `5` (Index MCP) | `4` (Thumb Tip) | `(x[5]*100 - x[4]*100) > 6` |

---

## Project Structure

```text
Hand-Gesture-Control-Based-System/
├── hand_gesture_control.py                      # Main application script
├── requirements.txt                             # Python dependencies
├── .gitignore                                   # Git ignore rules
├── README.md                                    # Project documentation
└── docs/
    └── Hand_Gesture_Control_Based_System_Thesis.pdf   # 12-page formatted project thesis
```

---

## Installation & Setup

### Prerequisites
- **Python:** 3.8 – 3.12 (recommended for `mediapipe.solutions.hands` compatibility)
- **Hardware:** Built-in or USB webcam
- **OS:** Windows, macOS, or Linux (note: macOS requires Accessibility permissions for PyAutoGUI; Linux X11/Wayland permissions may apply)

### Steps

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Anuragtiwari-agt/Hand-Gesture-Control-Based-System.git
   cd Hand-Gesture-Control-Based-System
   ```

2. **Create and activate a virtual environment (recommended):**
   ```bash
   python -m venv .venv
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   > **Note:** `hand_gesture_control.py` uses the `mp.solutions.hands` legacy Solutions API, which requires `mediapipe < 0.10.30`.

4. **Run the application:**
   ```bash
   python hand_gesture_control.py
   ```

5. **Exit:** Press the **`Esc`** key while the `"window"` preview window is focused to release the webcam and close the application.

---

## Known Limitations & Analytical Notes

A detailed technical evaluation (also documented in Chapter 7 of the thesis PDF) highlights several characteristics of the current implementation:
1. **Upright Hand Assumption:** Finger extension uses vertical `y`-coordinate differences, requiring the hand to be oriented upright toward the camera.
2. **Thumb Orientation & Scale Sensitivity:** Thumb detection checks `landmark[5].x - landmark[4].x > 0.06` (`* 100 > 6`), which assumes a specific hand orientation in the mirrored frame and a fixed horizontal distance threshold.
3. **Minimal Debounce Interval:** The transition gate `(end_time - start_time) > 0.002` (2 ms) triggers on nearly every state transition without filtering brief single-frame landmark jitter.
4. **PyAutoGUI Default Pause:** PyAutoGUI defaults to `PAUSE = 0.1` seconds per call, introducing a brief 100 ms frame pause whenever a key is dispatched.

---

## Author

**Anurag Tiwari**  
GitHub: [@Anuragtiwari-agt](https://github.com/Anuragtiwari-agt)
