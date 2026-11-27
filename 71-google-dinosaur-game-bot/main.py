"""Google Dinosaur Game Bot — pyautogui + Pillow.

SAFETY: This only runs when YOU start it. Calibrate the placeholder
coordinates for your screen first (see README), switch to the
chrome://dino game, and move the mouse to a screen corner to trigger
pyautogui's fail-safe stop. Press Ctrl+C to quit.
"""
import time

try:
    import pyautogui
    from PIL import ImageGrab
except ImportError as e:
    print(f"Missing dependency: {e}. Run: pip install -r requirements.txt")
    raise SystemExit(1)

pyautogui.FAILSAFE = True

# --- PLACEHOLDER coordinates — calibrate for your screen / window ---
# Region just ahead of the dinosaur where obstacles (cacti / birds) appear.
DETECTION_BOX = (340, 380, 420, 420)  # (left, top, right, bottom)
DARK_THRESHOLD = 100  # pixels darker than this count as an obstacle


def obstacle_ahead():
    screenshot = ImageGrab.grab(bbox=DETECTION_BOX).convert("L")
    pixels = list(screenshot.getdata())
    dark = sum(1 for p in pixels if p < DARK_THRESHOLD)
    return dark > 20  # a cluster of dark pixels = obstacle


def main():
    print("Dino bot starting in 3 seconds — switch to chrome://dino and press Space to start...")
    time.sleep(3)
    pyautogui.press("space")
    try:
        while True:
            if obstacle_ahead():
                pyautogui.press("space")
                time.sleep(0.12)  # avoid double-jumps for one obstacle
    except KeyboardInterrupt:
        print("Bot stopped.")
    except pyautogui.FailSafeException:
        print("Fail-safe triggered (mouse in corner). Bot stopped.")


if __name__ == "__main__":
    main()
