import string
import itertools
import time

try:
    import keyboard
except ImportError:
    print("Installing keyboard...")
    import subprocess
    subprocess.check_call(["pip", "install", "keyboard"])
    import keyboard

def generate_all_codes():
    letters = string.ascii_uppercase
    for combo in itertools.product(letters, repeat=6):
        yield "".join(combo)

def main():
    total = 26 ** 6
    print(f"Total combinations: {total:,}")
    print("You have 10 seconds to click on the text box...")
    print("Press ESC at any time to stop.\n")
    for i in range(10, 0, -1):
        print(f"  Starting in {i}...", end="\r")
        time.sleep(1)
    print()

    count = 0
    start = time.time()

    for code in generate_all_codes():
        if keyboard.is_pressed("esc"):
            print(f"\nStopped by user at code: {code}")
            break

        count += 1

        keyboard.write(code)
        keyboard.press_and_release("enter")
        keyboard.press_and_release("ctrl+a")
        keyboard.press_and_release("backspace")

        if count % 100 == 0:
            elapsed = time.time() - start
            speed = count / elapsed if elapsed > 0 else 0
            print(f"[{count:,}/{total:,}] {speed:.0f}/sec | Trying: {code}", end="\r")

    elapsed = time.time() - start
    print(f"\nDone! Tried {count:,} codes in {elapsed:.1f}s")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n\nERROR: {e}")
    input("\nPress Enter to close...")
