# NOVA Robotics Lab

NOVA is my personal robotics project exploring the architecture of a desktop AI companion through an interactive 3D visualization and a software-simulated motion controller with browser-based face detection and voice commands.

[**Launch NOVA Robotics Lab (v0.5)**](https://estebansito1.github.io/NOVA-Robotics-Lab/)

[![NOVA 3D concept preview](nova-preview.jpg)](https://estebansito1.github.io/NOVA-Robotics-Lab/)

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

**Virtual prototype v0.5.** The browser demo implements software-simulated motion, not a physical robot. Webcam face-detection inference runs locally in the browser; physical hardware integration, calibrated motion, general conversational AI and physical validation remain planned. Camera frames are not recorded or uploaded by the app. The detector runtime and model require internet access for loading. The preview image shows the original 3D concept.

**Author:** Esteban Naranjo
