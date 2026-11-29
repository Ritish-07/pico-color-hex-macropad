# Color-to-Hex Designer Macro Pad

## 1. My Project
The **Color-to-Hex Designer Macro Pad** is a USB HID input device built with a **Raspberry Pi Pico**, a **TCS3200 color sensor module**, and a **TTP224 4-channel capacitive touch sensor module**. Holding a colored surface or object near the color sensor and tapping the capacitive touch pads lets you scan, lock, and type `#HEX` or `rgb(...)` color strings directly into any active application on your computer.

## 2. What Is This Useful For
* **Design and UI/UX workflows:** Capture colors from physical materials, packaging, or samples and type `#HEX` or `rgb(...)` values directly into design or styling tools.
* **Macro input and prototyping:** Provides four capacitive touch pads alongside USB keyboard emulation using CircuitPython.
* **Embedded hardware learning:** Demonstrates frequency-to-color sensing, capacitive touch sensing, and USB Human Interface Device (HID) output on a microcontroller.

## 3. What I Did There
* Wired the Raspberry Pi Pico to the TCS3200 color sensor (`GP2`–`GP6`) and TTP224 capacitive touch module (`GP10`–`GP13`) on the 3.3V logic rail.
* Tied the TCS3200 `OE` (Output Enable) pin to `GND` so the frequency output stays active while the onboard white LEDs remain powered from `3V3(OUT)`.
* Mapped the four TTP224 touch pads in CircuitPython to scan and lock colors, type `#HEX`, type `rgb(r, g, b)`, and toggle status/print the locked color.
* Updated `read_channel()` to index captured `PulseIn` durations (`pulse_in[i]`) and configured `RED_MIN`/`RED_MAX`, `GREEN_MIN`/`GREEN_MAX`, and `BLUE_MIN`/`BLUE_MAX` calibration thresholds.

## 4. Circuit Diagram
Add your wiring image in the repository (for example, `images/circuit.png`) and reference it here:

![Circuit Diagram](images/circuit.png)

### Pin Connections

| Raspberry Pi Pico Pin | Module | Module Pin | Function |
| :--- | :--- | :--- | :--- |
| `3V3(OUT)` (Pin 36) | TCS3200 & TTP224 | `VCC` | 3.3V power supply |
| `GND` (Pin 3 / Pin 38) | TCS3200 & TTP224 | `GND` & `OE` | Common ground and active-low output enable |
| `GP2` (Pin 4) | TCS3200 | `S0` | Frequency scaling select |
| `GP3` (Pin 5) | TCS3200 | `S1` | Frequency scaling select |
| `GP4` (Pin 6) | TCS3200 | `S2` | Color filter select |
| `GP5` (Pin 7) | TCS3200 | `S3` | Color filter select |
| `GP6` (Pin 9) | TCS3200 | `OUT` | Frequency output signal |
| `GP10` (Pin 14) | TTP224 | `OUT1` | Touch Pad 1 — Scan and lock color |
| `GP11` (Pin 15) | TTP224 | `OUT2` | Touch Pad 2 — Type `#HEX` code |
| `GP12` (Pin 16) | TTP224 | `OUT3` | Touch Pad 3 — Type `rgb(r, g, b)` string |
| `GP13` (Pin 17) | TTP224 | `OUT4` | Touch Pad 4 — Toggle status / print locked color |

## 5. Procedure and Libraries

### Required Libraries
* **External library:** `adafruit_hid` (copy the `adafruit_hid` folder from the matching CircuitPython Library Bundle into `CIRCUITPY/lib/`).
* **Built-in CircuitPython modules:** `time`, `board`, `digitalio`, `pulseio`, `usb_hid`.

### Setup Steps
1. **Install CircuitPython:** Put the Raspberry Pi Pico into `BOOTSEL` mode, connect it over USB, and copy the CircuitPython `.uf2` firmware onto `RPI-RP2` until it restarts as `CIRCUITPY`.
2. **Add `adafruit_hid`:** Download the CircuitPython bundle for your firmware version and place `adafruit_hid` inside `CIRCUITPY/lib/`.
3. **Upload `code.py`:** Open **Thonny** with the interpreter set to **CircuitPython (generic)**, paste `code.py` onto the `CIRCUITPY` drive, and save (`Ctrl+S`).
4. **Calibrate sensor channels:** Place white and dark reference surfaces roughly 5–10 mm from the TCS3200 sensor, trigger a scan, check the values printed in the Shell, and adjust `RED_MIN`/`RED_MAX`, `GREEN_MIN`/`GREEN_MAX`, and `BLUE_MIN`/`BLUE_MAX` as needed.
5. **Test typing output:** Focus any text input or editor on your computer, tap Pad 1 to scan and lock a color, then tap Pad 2 for `#HEX` or Pad 3 for `rgb(...)`.