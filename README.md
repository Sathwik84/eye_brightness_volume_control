# 👀 Eye Brightness & Volume Control

A real-time Human-Computer Interaction (HCI) application that uses your computer's webcam to control screen brightness, volume level, and media playback using hand gestures and eye closure detection.

---

## 🛠️ Features & Controls

| Gesture / Event | Action | How It Works |
|-----------------|--------|--------------|
| **👁️ Both Eyes Closed** | **Decrease Brightness** | Detects eye aspect ratio (EAR) drop to dim screen brightness. |
| **👁️ Both Eyes Open** | **Stop Dimming** | Restores normal state, stopping brightness change. |
| **🖐️ Open Hand (5 Fingers)** | **Volume Up** | Counts open fingers on hand mesh to increase system volume. |
| **✊ Fist (0 Fingers)** | **Volume Down** | Detects closed fist to lower system volume. |
| **✌️ Peace Sign (2 Fingers)** | **Play / Pause** | Toggle media play/pause state. |
| **🤟 3 Fingers** | **Next Track** | Skip to next track in media player. |
| **🖖 4 Fingers** | **Previous Track** | Skip to previous track in media player. |

---

## 📂 Project Structure

- 📄 **`main.py`**: The application's entrypoint, orchestrating real-time camera capture and gesture dispatching.
- 📄 **`eye_utils.py`**: Computer vision algorithms for processing facial landmarks and eye aspect ratio (EAR).
- 📄 **`system_control.py`**: Interacts with the Windows system API (`pycaw`, `pyautogui`, `screen-brightness-control`) to execute volume and brightness adjustments.
- 📄 **`requirements.txt`**: List of required python libraries.

---

## 🚀 Setup & Execution

### 1. Install System Dependencies
Make sure you have a camera active, and run the following command to install the required libraries:
```bash
pip install -r requirements.txt
```

### 2. Run the Application
Start the gesture-control loop by executing:
```bash
python main.py
```

### 3. Exiting
To shut down the camera feed and exit the program, simply press the key **`q`** while the video display window is focused.

---

## 📝 Important Notes
- **Lighting**: Ensure your face and hands are well-lit for accurate landmark coordinates.
- **System Permissions**: Pycaw and pyautogui require standard terminal execution permissions to capture media hotkeys and control volume devices.
