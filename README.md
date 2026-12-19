# NOVA Robotics Lab

NOVA is my personal robotics project exploring the architecture of a desktop AI companion through an interactive 3D visualization and a software-simulated motion controller.

[**Launch NOVA Robotics Lab (v0.3)**](https://estebansito1.github.io/NOVA-Robotics-Lab/)

[![NOVA 3D concept preview](nova-preview.jpg)](https://estebansito1.github.io/NOVA-Robotics-Lab/)

## Interactive lab

- **3D architecture:** Rotate, zoom, inspect components, and switch between assembled, cutaway and exploded views.
- **Virtual hardware and motion control:** Command two virtual servo axes and adjust the simulated speed.
- **Computer vision:** Move a simulated target to guide the robot head; real webcam integration is planned.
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

HTML, CSS, JavaScript, Three.js and GitHub Pages.

## Project status

**Virtual prototype v0.3.** The browser demo implements software-simulated motion, not a physical robot. Hardware integration, actual camera tracking, AI inference and physical validation remain planned. The preview image shows the original 3D concept.

**Author:** Esteban Naranjo
