# Smart Pedestrian Crosswalk

## Goal

The goal of this task is to develop a smart pedestrian crosswalk warning system, which improves road safety at night by detecting approaching pedestrians and activating a high-visibility LED warning beacon.

The crosswalk waiting zone is monitored by a **Passive Infrared (PIR) motion sensor** (HC-SR501) oriented toward the sidewalk approach.

The crosswalk signal pole is equipped with a **warning LED** connected in series with a current-limiting resistor (270 ohm or 330 ohm). When a pedestrian is detected, the system turns the LED on; when no pedestrian is detected, it turns the LED off.

In case the LED does not light up automatically, the pedestrian can press a manual button to keep the warning LED turned on for **10 seconds**.

To recap, the following sensors and actuators are present:

* One passive infrared (PIR) motion sensor (HC-SR501) to detect pedestrian presence.
* One tactile pushbutton for manual 10-second activation.
* One warning LED (with series resistor) to alert approaching vehicles.

The communication between the main board and the other components happens with GPIO pins; GPIO communication is configured in **BOARD mode** (physical pin numbering 1–40). For further details on how to use the GPIO library refer to the `mock.GPIO` class in the source code (for PC development) or `RPi.GPIO` (for physical Raspberry Pi deployment).

Handle any error situation that you may encounter by throwing the `SmartCrosswalkError` exception.

---

## Hardware Wiring Summary (BOARD Mode)

| Component                 | Pin Function   | RPi Physical Pin (BOARD) | Electrical Notes                                                       |
|:--------------------------|:---------------|:------------------------:|:-----------------------------------------------------------------------|
| **PIR Sensor (HC-SR501)** | `VCC` / `GND`  |    **Pin 2** (5 Volt)    | Internal regulator outputs 3.3 Volt on `OUT`                           |
| **PIR Sensor (HC-SR501)** | `OUT` (Signal) |  **Pin 13**  | Digital input (`HIGH` = motion, `LOW` = idle)                          |
| **Manual Button**         | Contact A/B    |  **Pin 16**  | Configured with `PUD_UP` (`LOW` when pressed)                          |
| **Warning LED**           | Anode (`+`)    |  **Pin 12**  | Connect Cathode (`-`) via 270 ohm or 330 ohm resistor to Pin 9 (`GND`) |

---

## Instructions

Take a look at the provided project, which contains the following classes:

* `SmartCrosswalk`: you will implement your control methods here.
* `SmartCrosswalkError`: exception that you will raise to handle errors.
* `SmartCrosswalkTest`: unit test suite to verify the system behavior.
* `mock.GPIO`: contains the mocked methods for GPIO functionalities.

Remember, you are **NOT ALLOWED** to modify the provided API in any way (i.e., class names, method names, parameter types, return types). You can however add fields, helper methods, or classes, as long as you comply with the provided API.

The requirements of the software system to be implemented are divided into a set of **USER STORIES**, which serve as a to-do list. Handle the requirements specified in the user stories one at a time in the provided order.

---

## User Stories

### 1. LED control

The crosswalk pole is equipped with a warning LED connected to the main board via **pin 12 (BOARD mode)** in series with a 270 ohm or 330 ohm resistor. Communication with the LED happens via the `GPIO.output` function. The pin has already been set up in the constructor of the `SmartCrosswalk` class.

Since at the software level there is no direct way to read back the physical light emission of the LED, use the boolean instance variable `self.beacon_on`, defined in the constructor of the `SmartCrosswalk` class, to keep track of the state of the warning LED.

If the `state` argument passed to the method is not a boolean (`bool`), raise a `SmartCrosswalkError`.

**Requirement**:

* Implement `SmartCrosswalk.set_beacon(state: bool) -> None` to turn the warning LED on (`GPIO.HIGH`) or off (`GPIO.LOW`) and update `self.beacon_on`.

---

### 2. Pedestrian presence detection

A passive infrared (PIR) motion sensor (HC-SR501), placed at the edge of the sidewalk, is used to determine whether or not a pedestrian is present at the crosswalk.

The sensor has a digital output pin connected to the board on **pin 13 (BOARD mode)**. The communication with the sensor happens via the `GPIO.input` function. The pin has already been set up in the constructor of the `SmartCrosswalk` class.

The output of the PIR sensor is a digital signal classified into two categories:

* **Non-Zero (`GPIO.HIGH`)**: indicates that a pedestrian is detected in front of the sensor.
* **Zero (`GPIO.LOW`)**: nothing is detected in front of the sensor.

If the value returned by `GPIO.input` is neither `0` (`GPIO.LOW`) nor `1` (`GPIO.HIGH`), raise a `SmartCrosswalkError`.

**Requirement**:

* Implement `SmartCrosswalk.check_pedestrian_presence() -> bool` to verify whether a pedestrian is waiting at the crosswalk.

---

### 3. Manual button activation (10-second override)

As a safety backup, a pedestrian can press a tactile pushbutton connected on **pin 16 (BOARD mode)** with an internal pull-up resistor (`GPIO.PUD_UP`, already configured in the constructor).

Reading the manual button via `GPIO.input`:

* **Zero (`GPIO.LOW`)**: indicates that the button is **pressed**.
* **Non-Zero (`GPIO.HIGH`)**: indicates that the button is **released**.
* If the value returned by `GPIO.input` is neither `0` (`GPIO.LOW`) nor `1` (`GPIO.HIGH`), raise a `SmartCrosswalkError`.

When `activate_manual_beacon()` is called:

* If `is_button_pressed()` is `True`, turn the LED **on** (`set_beacon(True)`), wait **10 seconds** (`time.sleep(10.0)`), and then turn the LED **off** (`set_beacon(False)`).
* This manual activation does **not** check the PIR sensor.
* If the button is not pressed, do nothing.

**Requirements**:

* Implement `SmartCrosswalk.is_button_pressed() -> bool` to read the manual button on pin 16.
* Implement `SmartCrosswalk.activate_manual_beacon() -> None` to keep the warning LED on for 10 seconds when the button is pressed.

---

### 4. General crosswalk management (PIR + button polling)

The main control step coordinates both the manual button and the automatic PIR sensor so it can be called repeatedly in a polling loop:

1. First, handle any manual button press by calling `activate_manual_beacon()`.
2. Then, read the PIR sensor via `check_pedestrian_presence()`:
   * If a pedestrian is detected (`True`), turn the LED **on** (`set_beacon(True)`).
   * If no pedestrian is detected (`False`), turn the LED **off** (`set_beacon(False)`).

**Requirement**:

* Implement `SmartCrosswalk.manage_crosswalk() -> None` to perform one full polling step of the manual button and PIR sensor.
