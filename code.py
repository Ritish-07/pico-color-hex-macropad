import time
import board
import digitalio
import pulseio
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS

# --- 1. USB Keyboard Setup ---
keyboard = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUS(keyboard)

# --- 2. Touch Sensor Setup (TTP224) ---
pad1 = digitalio.DigitalInOut(board.GP10) # Scan & Lock
pad2 = digitalio.DigitalInOut(board.GP11) # Type HEX
pad3 = digitalio.DigitalInOut(board.GP12) # Type RGB
pad4 = digitalio.DigitalInOut(board.GP14) # Extra / Status toggle

for pad in (pad1, pad2, pad3, pad4):
    pad.direction = digitalio.Direction.INPUT
    pad.pull = digitalio.Pull.DOWN

# --- 3. Color Sensor Setup (TCS3200, OE tied to GND) ---
s0 = digitalio.DigitalInOut(board.GP2)
s1 = digitalio.DigitalInOut(board.GP3)
s2 = digitalio.DigitalInOut(board.GP4)
s3 = digitalio.DigitalInOut(board.GP5)
onboard_led = digitalio.DigitalInOut(board.LED)

for pin in (s0, s1, s2, s3, onboard_led):
    pin.direction = digitalio.Direction.OUTPUT

# Set frequency scaling to 20% (S0=HIGH, S1=LOW)
s0.value = True
s1.value = False

# PulseIn reads the square wave from TCS3200 OUT pin
pulse_in = pulseio.PulseIn(board.GP6, maxlen=10, idle_state=True)

# --- Calibration Values ---
RED_MIN, RED_MAX = 25, 250
GREEN_MIN, GREEN_MAX = 30, 280
BLUE_MIN, BLUE_MAX = 20, 240

def map_value(x, in_min, in_max, out_min=255, out_max=0):
    val = int((x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)
    return max(0, min(255, val))

def read_channel(s2_state, s3_state):
  s2.value = s2_state
  s3.value = s3_state
  time.sleep(0.02)
  pulse_in.clear()
  pulse_in.resume()
  time.sleep(0.05)
  pulse_in.pause()
  count = len(pulse_in)
  if count > 0:
    total = 0
    for i in range(count):
      total += pulse_in[i]
    return total / count
  return 250

def scan_color():
    onboard_led.value = True
    r_pw = read_channel(False, False) # Red filter
    g_pw = read_channel(True, True)   # Green filter
    b_pw = read_channel(False, True)  # Blue filter
    
    r = map_value(r_pw, RED_MIN, RED_MAX)
    g = map_value(g_pw, GREEN_MIN, GREEN_MAX)
    b = map_value(b_pw, BLUE_MIN, BLUE_MAX)
    onboard_led.value = False
    return (r, g, b)

locked_rgb = (255, 255, 255)
locked_hex = "#FFFFFF"
status_mode = False

print("Color Macro Pad Ready! Touch Pad 1 to scan.")

while True:
    # PAD 1: Scan and Lock Color
    if pad1.value:
        locked_rgb = scan_color()
        locked_hex = "#{:02X}{:02X}{:02X}".format(*locked_rgb)
        print(f"Scanned -> RGB: {locked_rgb} | HEX: {locked_hex}")
        time.sleep(0.4)

    # PAD 2: Type HEX Code into active window
    elif pad2.value:
        layout.write(locked_hex)
        time.sleep(0.4)

    # PAD 3: Type RGB Value into active window
    elif pad3.value:
        layout.write(f"rgb({locked_rgb[0]}, {locked_rgb[1]}, {locked_rgb[2]})")
        time.sleep(0.4)

    # PAD 4: Re-print current locked color or toggle indicator
    elif pad4.value:
        status_mode = not status_mode
        onboard_led.value = status_mode
        print(f"Locked Color -> HEX: {locked_hex} | RGB: {locked_rgb}")
        time.sleep(0.4)

    time.sleep(0.05)
