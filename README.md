# AI-Powered Gesture & Voice Control System (AIoT)

> A Multimodal AI interface for Smart Home Automation using Computer Vision and Natural Language Processing (NLP).

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer_Vision-green)
![MediaPipe](https://img.shields.io/badge/MediaPipe-ML_Pipeline-orange)
![Arduino](https://img.shields.io/badge/Hardware-Arduino_Uno-teal)

## Overview
This project implements a **Multimodal Human-Computer Interaction (HCI)** system that leverages **Deep Learning** for real-time hand tracking and **Speech Recognition** models for voice command processing. It serves as an **Edge AI** prototype where visual and audio inputs are processed locally on the host machine to control IoT hardware endpoints via Serial communication.

## AI & Technical Architecture

### 1. Computer Vision Pipeline (Vision AI)
- **Model**: Google MediaPipe Hands (Deep Neural Network).
- **Architecture**: Single-shot palm detection model + Hand landmark 3D regression model.
- **Inference**: Real-time extraction of 21 3D hand landmarks (x, y, z coordinates).
- **Heuristics**: Geometric analysis of finger joint positions to classify static gesture states (Thumb Up, Index Point, etc.) with temporal debouncing for stability.

### 2. Natural Language Processing (Audio AI)
- **Wake Word Trigger**: Multimodal trigger mechanism—Voice recognition is gated by a specific visual gesture (Pinky Finger Hold) to prevent false positives.
- **ASR (Automatic Speech Recognition)**: Uses Google Speech Recognition API (Hidden Markov Models / Deep Neural Networks) to convert audio waveforms into text tokens.
- **Semantic Mapping**: Token matching algorithm maps natural language phrases ("Turn on the light") to deterministic hardware control codes.

### 3. Hardware Integration (IoT)
- **Protocol**: UART Serial Communication (9600 baud).
- **Actuators**: Microcontroller (Arduino Uno) actuating Servos, DC Motors, LEDs, and Buzzers based on inference results.

## Features
- **Real-time 3D Hand Tracking**: Low-latency gesture recognition (<50ms).
- **Multimodal Context Switching**: Seamlessly transition from Visual Control to Voice Control using specific gestures.
- **Interactive HUD**: Visual feedback overlay displaying inference confidence and system state on the video feed.

## Hardware Stack
- **Compute**: PC/Laptop (Python Runtime)
- **Microcontroller**: Arduino Uno R3
- **Sensors**: Webcam (Visual Input), Microphone (Audio Input)
- **Actuators**:
  - Servo Motor (SG90)
  - DC Motor
  - LED
  - Piezo Buzzer
  - I2C LCD Display

## Installation

### 1. Embedded Firmware
1. Open `firmware/SmartHomeController/SmartHomeController.ino` in Arduino IDE.
2. Compile and Flash to the Arduino board.

### 2. AI Host Environment
1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/AI-Smart-Home.git
   ```
2. Create a virtual environment (Recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate # or venv\Scripts\activate on Windows
   ```
3. Install AI dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *(Includes `mediapipe`, `opencv-python`, `SpeechRecognition`, `pyaudio`)*

## Usage
Start the Inference Engine:
```bash
python src/main.py
```
**Controls:**
- **Visual Gestures**:
  - 👍 **Thumb**: Light Control (Binary Classification)
  - ☝️ **Index**: Door Actuator (Servo)
  - 🖕 **Middle**: Ventilation (DC Motor)
  - 💍 **Ring**: Security Alarm (Buzzer)
- **Multimodal Interaction**:
  - **Pinky Hold (1.5s)**: Activates NLP Listening Mode.
  - Speak command: *"Turn on the light"*, *"Stop all devices"*.

## Project Structure
- `src/`: Python source code containing the AI pipelines.
  - `hand_detector.py`: MediaPipe Abstraction Layer.
  - `voice_recognizer.py`: NLP Interface.
- `firmware/`: C++ code for the embedded controller.

## License
MIT
