# NOVA Robotics Lab

NOVA is my personal robotics project exploring the architecture of a desktop AI companion through an interactive 3D visualization and a software-simulated motion controller with browser-based face detection and voice commands.

[**Launch NOVA Robotics Lab (v0.5)**](https://estebansito1.github.io/NOVA-Robotics-Lab/)

[![NOVA 3D concept preview](nova-preview.jpg)](https://estebansito1.github.io/NOVA-Robotics-Lab/)

[**New: NOVA v0.6 — Conversation preview**](https://estebansito1.github.io/NOVA-Robotics-Lab/conversation.html)

The v0.6 public preview retains the original robot, motion, camera and voice features, and adds a scripted conversation interface with temporary session memory. Try “My name is Esteban” followed by “What is my name?” or ask about the ESP32. Responses in the public preview are explicitly scripted, not LLM-generated. The original v0.5 demo remains available above.

[**New: NOVA v0.7 — Hardware & fixed touchscreen preview**](https://estebansito1.github.io/NOVA-Robotics-Lab/design.html)

The new 3D concept retains the original white enclosure and interactive lab. The upper camera module pans and tilts while the 5-inch belly touchscreen remains stationary. The virtual screen can show a built-in GPU diagram, browser camera preview (when enabled), virtual diagnostics, and scripted conversation replies. Try “Show me a GPU” in Voice & conversation. Web image retrieval, generated images, local LLM inference on Jetson, and physical motion are not yet implemented or validated.

## v0.7 hardware inventory

| Component | Status | Role |
| --- | --- | --- |
| NVIDIA Jetson Orin Nano Super Developer Kit (8 GB) | Acquired | Linux edge AI / GPU inference |
| Kingston KC3000 512 GB M.2 2280 NVMe | Selected, supplied by friend | JetPack, models and project storage |
| Waveshare IMX219-160 IR-CUT 8 MP | Ordered | Wide-angle day/night camera with IR illuminators |
| USB audio codec for Jetson Nano | Ordered | Microphone and speaker playback |
| Waveshare 5-inch HDMI capacitive touchscreen (800 × 480) | Ordered | Fixed belly display and touch interface |
| ESP32 boards | Owned | Servo control and sensor firmware |
| Two-axis micro-servo pan/tilt kit | Under consideration | Camera-only motion |
| Camera ribbon adapter, DisplayPort-to-HDMI adapter, servo power supply and printed enclosure | To validate / source | Physical integration |

The virtual geometry is illustrative and is not manufacturing CAD. Before assembly, confirm camera ribbon pinout, camera driver support, display adapter and USB touch compatibility, USB audio operation, servo torque/power and cable routing. No physical hardware is currently connected to the web demo.

## Local AI development (v0.6)

Ollama is the planned local conversational engine. A separate Python-based local development package connects to Ollama on loopback, detects installed models, and sends recent conversation context to a selected local model. This backend runs on the developer's computer, not GitHub Pages. The local server connection has been established on the development Mac; a language model has not yet been downloaded and real LLM inference is not yet validated. No public access to the local server is required.

## Interactive lab

- **3D architecture:** Rotate, zoom, inspect components, and switch between assembled, cutaway and exploded views.
- **Virtual hardware and motion control:** Command two virtual servo axes and adjust the simulated speed.
- **Computer vision:** Start webcam face tracking to drive the virtual head with real face positions, or use the simulated target fallback.
- **Voice interaction:** Speak or type fixed commands for virtual head movement, motion sweeps and system status, with spoken feedback. Browser speech recognition may require a remote speech service; typed commands remain available.
- **AI processing:** Explore proposed local and hybrid processing architectures.
- **Diagnostics:** Monitor simulated angles and tracking error; test virtual connection loss and recovery.

## Planned hardware

| Component | Purpose |
| --- | --- |
| NVIDIA Jetson Orin Nano | Edge AI and local neural network inference |
| ESP32 | Firmware, sensor reading and motion control |
| Camera and audio module | Visual and voice interaction |
| Pan/tilt servos | Two-axis head movement |
| Power and cooling | Power distribution and thermal management |

## Technologies

HTML, CSS, JavaScript, Three.js, MediaPipe Face Detector (BlazeFace), Web Speech API and GitHub Pages.

## Project status

**Virtual prototype v0.7 (hardware design preview), with v0.5 and v0.6 preserved.** The browser demo implements software-simulated motion, not a physical robot. Webcam face-detection inference runs locally in the browser; physical hardware integration, calibrated motion, general conversational AI and physical validation remain planned. Camera frames are not recorded or uploaded by the app. The detector runtime and model require internet access for loading. The preview image shows the original 3D concept.

**Author:** Esteban Naranjo
