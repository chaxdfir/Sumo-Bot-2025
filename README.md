# Sumo-Bot-2025
# Sumo Bot 2025 🤖

## 📌 Overview

This project is an autonomous sumo robot developed for a 2025 robotics competition.
The robot uses infrared sensors and an ultrasonic sensor to detect opponents, avoid the ring boundary, and execute attack strategies in real time.

## 🚀 Features 🤖

* Autonomous opponent detection using ultrasonic sensor
* Edge detection using infrared sensors
* Aggressive attack mode when opponent is detected
* Escape behavior to avoid leaving the arena
* Search mode with dynamic turning patterns
* Real-time decision making

## 🛠️ Technologies Used 🤖

* Programming Language: Python (MicroPython / CircuitPython)
* Microcontroller: IdeaBoard
* Sensors:

  * Infrared sensors (edge detection)
  * Ultrasonic sensor (HC-SR04)
* Actuators:

  * Dual motor control

## 🧠 System Logic 🤖

The robot operates using a priority-based decision system:

1. **Edge Detection (Highest Priority)**

   * If white line is detected → execute escape maneuver

2. **Attack Mode**

   * If opponent is within 45 cm → move forward at full speed

3. **Search Mode**

   * If no opponent detected → rotate and scan arena

## ⚙️ Code Structure 🤖

Main components of the system:

* `leer_sensores()` → Reads infrared sensors
* `movimiento_agresivo()` → Full speed attack
* `escape_borde()` → Avoids leaving the arena
* `girar()` → Rotational search behavior
* `buscar_oponente()` → Scanning pattern
* Main loop → Decision-making logic

## 📂 Project Structure 🤖

* `/src` → Main robot code
* `/docs` → Documentation (optional)
* `/hardware` → Circuit diagrams (optional)

## 🔐 Cybersecurity Perspective 🤖

This project also considers basic cybersecurity concepts in embedded systems:

### 🛡️ Threat Model

Possible vulnerabilities:

* Sensor spoofing (fake signals to confuse the robot)
* Ultrasonic interference
* Manipulation of infrared readings
* Hardware-level noise attacks

### 🔒 Mitigations

* Sensor value validation
* Threshold-based decision making
* Redundant sensor checks
* Fail-safe escape behavior

## 📷 Demo 🤖


## 📈 Future Improvements 🤖

* Implement AI-based opponent tracking
* Improve resistance to sensor spoofing
* Add secure communication between modules
* Optimize movement strategies

## 👤 Author 🤖

J. Andrés Chavarría Zamora
