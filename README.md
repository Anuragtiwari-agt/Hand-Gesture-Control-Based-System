<div align="center">

<img src="assets/header_banner.svg" alt="Hand Gesture Control Based System Animated Banner" width="100%" />

<br/><br/>

[![Python](https://img.shields.io/badge/Python-3.8%E2%80%933.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.8%2B-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org/)
[![MediaPipe](https://img.shields.io/badge/MediaPipe-Hands_21_Landmarks-0097A7?style=for-the-badge&logo=google&logoColor=white)](https://developers.google.com/mediapipe)
[![PyAutoGUI](https://img.shields.io/badge/PyAutoGUI-Keyboard_Automation-10B981?style=for-the-badge)](https://pyautogui.readthedocs.io/)
[![Thesis PDF](https://img.shields.io/badge/Thesis_PDF-12_Pages-E11D48?style=for-the-badge&logo=adobeacrobatreader&logoColor=white)](docs/Hand_Gesture_Control_Based_System_Thesis.pdf)

<p>
  <b>Touchless Human–Computer Interaction</b> powered by real-time monocular RGB hand tracking.<br/>
  Translates <code>0–5</code> extended fingers into live OS keyboard controls — no depth sensors or wearables required.
</p>

[Gesture Demo](#-gesture-showcase) • [Explanatory Video](#-explanatory-video) • [Pipeline](#-animated-architecture-pipeline) • [Quick Start](#-installation--setup) • [12-Page Thesis](docs/Hand_Gesture_Control_Based_System_Thesis.pdf)

</div>

---

## 🎥 Gesture Showcase

The animated showcase below demonstrates **all 6 hand postures** (`0` through `5` extended fingers) detected by `count_fingers()` and the exact keyboard events triggered via PyAutoGUI:

<div align="center">
  <img src="assets/gesture_showcase.gif" alt="Hand Gesture Control Showcase GIF" width="92%" />
</div>

### Gesture-to-Command Mapping

| Fingers Extended | Posture | Triggered Key | Typical Control Actions |
| :---: | :--- | :---: | :--- |
| **0** | Closed Fist | *Reset (`prev = 0`)* | Neutral resting state before repeating a gesture |
| **1** | Index Finger Up | `right` (`→`) | Next presentation slide, seek forward, move right |
| **2** | Peace / Two Fingers | `left` (`←`) | Previous slide, rewind media, move left |
| **3** | Three Fingers Up | `up` (`↑`) | Volume up, scroll up, jump |
| **4** | Four Fingers Up | `down` (`↓`) | Volume down, scroll down, crouch |
| **5** | Open Palm | `space` (`␣`) | Play / pause video or audio, confirm |

---

## 🎬 Explanatory Video

Click the animated preview below to open the **Full HD (1280×720) Explanatory Video** ([`assets/explanatory_video.mp4`](assets/explanatory_video.mp4)) covering project motivation, the 5-stage computer vision pipeline, 21-landmark math (`thresh`), live gesture demonstration, and setup steps:

<div align="center">
  <a href="assets/explanatory_video.mp4">
    <img src="assets/video_preview.gif" alt="Watch Hand Gesture Control Explanatory Video" width="85%" />
  </a>
  <br/>
  <sub>
    <b>Click preview above</b> or open directly:
    <a href="assets/explanatory_video.mp4">View in GitHub (MP4)</a> •
    <a href="https://github.com/Anuragtiwari-agt/Hand-Gesture-Control-Based-System/raw/main/assets/explanatory_video.mp4">Download / Stream Raw MP4</a>
  </sub>
</div>

---

## ⚡ Animated Architecture Pipeline

<div align="center">
  <img src="assets/pipeline_animated.svg" alt="Animated Real-Time Processing Pipeline" width="100%" />
</div>

1. **Webcam Capture (`cv2.VideoCapture(0)`):** Reads live BGR frames from the default camera.
2. **Mirror & Color Conversion (`cv2.flip`, `cv2.cvtColor`):** Flips horizontally for natural mirror feedback and converts BGR to RGB for MediaPipe.
3. **21-Point Landmark Inference (`hands.Hands(max_num_hands=1)`):** Extracts normalized `(x, y, z)` coordinates for wrist, knuckles, and fingertips.
4. **Adaptive Geometric Classification (`count_fingers`):** Scales finger thresholds dynamically against palm height `(y[0] - y[9]) * 100 / 2`.
5. **State-Gated OS Automation (`pyautogui.press`):** Fires a single keystroke on gesture transitions (`prev != cnt`) and renders skeletal connections (`HAND_CONNECTIONS`).

---

## 📐 Landmark Geometry Details

<details>
<summary><b>Click to expand the 21-landmark detection rules used in <code>count_fingers()</code></b></summary>

<br/>

| Digit | Base / Reference Landmark | Tip Landmark | Condition Evaluated | Threshold Type |
| :--- | :---: | :---: | :--- | :--- |
| **Palm Scale** | `0` (Wrist) & `9` (Middle MCP) | — | `thresh = (y[0]*100 - y[9]*100) / 2` | Adaptive (50% palm height) |
| **Index** | `5` (Index MCP) | `8` (Index Tip) | `(y[5]*100 - y[8]*100) > thresh` | Adaptive vertical delta |
| **Middle** | `9` (Middle MCP) | `12` (Middle Tip) | `(y[9]*100 - y[12]*100) > thresh` | Adaptive vertical delta |
| **Ring** | `13` (Ring MCP) | `16` (Ring Tip) | `(y[13]*100 - y[16]*100) > thresh` | Adaptive vertical delta |
| **Pinky** | `17` (Pinky MCP) | `20` (Pinky Tip) | `(y[17]*100 - y[20]*100) > thresh` | Adaptive vertical delta |
| **Thumb** | `5` (Index MCP) | `4` (Thumb Tip) | `(x[5]*100 - x[4]*100) > 6` | Fixed lateral delta (6% width) |

</details>

---

## 🚀 Installation & Setup

### Prerequisites
- **Python:** `3.8 – 3.12`
- **Hardware:** Built-in or USB RGB webcam
- **OS:** Windows, macOS (grant Accessibility permission for PyAutoGUI), or Linux

### Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/Anuragtiwari-agt/Hand-Gesture-Control-Based-System.git
cd Hand-Gesture-Control-Based-System

# 2. Create and activate a virtual environment (recommended)
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the controller (Press Esc to release camera and exit)
python hand_gesture_control.py
```

> **MediaPipe Compatibility Note:** `hand_gesture_control.py` uses the `mp.solutions.hands` API, which requires `mediapipe<0.10.30` (already pinned in `requirements.txt`).

---

## 📁 Repository Structure

```text
Hand-Gesture-Control-Based-System/
├── hand_gesture_control.py                          # Main real-time gesture controller
├── requirements.txt                                 # Python package dependencies
├── .gitignore                                       # Git ignore rules
├── README.md                                        # Animated project documentation
├── assets/
│   ├── header_banner.svg                            # Animated SVG hero banner
│   ├── footer_banner.svg                            # Animated SVG wave footer banner
│   ├── pipeline_animated.svg                        # Animated SVG pipeline diagram
│   ├── gesture_showcase.gif                         # Animated 0-5 finger gesture showcase
│   ├── video_preview.gif                            # Animated preview thumbnail for MP4 video
│   └── explanatory_video.mp4                        # Full HD (1280x720) explanatory video
└── docs/
    └── Hand_Gesture_Control_Based_System_Thesis.pdf # 12-page formatted project thesis
```

---

## 🔍 Technical Audit & Thesis Documentation

A complete **12-page academic thesis** is included at [`docs/Hand_Gesture_Control_Based_System_Thesis.pdf`](docs/Hand_Gesture_Control_Based_System_Thesis.pdf), covering literature review, mathematical geometry, state-machine behavior, latency analysis, and enhancement proposals.

<details>
<summary><b>Click to expand known analytical limitations (Chapter 7 of the Thesis)</b></summary>

1. **Upright Hand Assumption:** Vertical `y`-delta checks assume the hand points upright toward the camera.
2. **Thumb Orientation & Scale Sensitivity:** `(x[5]*100 - x[4]*100) > 6` assumes a specific hand orientation in the mirrored frame and a fixed 6% horizontal span.
3. **Minimal Debounce Interval:** The `(end_time - start_time) > 0.002` (2 ms) gate fires on nearly every transition without filtering single-frame jitter.
4. **PyAutoGUI Default Pause:** PyAutoGUI defaults to `PAUSE = 0.1` seconds per keypress, adding a brief 100 ms frame pause during key injection.

</details>

---

<div align="center">

<a href="https://github.com/Anuragtiwari-agt/Hand-Gesture-Control-Based-System">
  <img src="assets/footer_banner.svg" alt="Hand Gesture Control Based System Animated Footer" width="100%" />
</a>

<br/><br/>

[![GitHub Profile](https://img.shields.io/badge/GitHub-@Anuragtiwari--agt-181717?style=for-the-badge&logo=github)](https://github.com/Anuragtiwari-agt)
[![Star Repo](https://img.shields.io/github/stars/Anuragtiwari-agt/Hand-Gesture-Control-Based-System?style=for-the-badge&color=F59E0B)](https://github.com/Anuragtiwari-agt/Hand-Gesture-Control-Based-System/stargazers)
[![Thesis PDF](https://img.shields.io/badge/Read-12--Page_Thesis-E11D48?style=for-the-badge&logo=adobeacrobatreader&logoColor=white)](docs/Hand_Gesture_Control_Based_System_Thesis.pdf)

<sub><b>Anurag Tiwari</b> • Hand Gesture Control Based System • Built with OpenCV, MediaPipe & PyAutoGUI</sub>

</div>
