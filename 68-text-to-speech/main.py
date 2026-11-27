"""Text to Speech — pyttsx3 with a graceful fallback if no engine is available."""


def get_engine():
    try:
        import pyttsx3
        return pyttsx3.init()
    except Exception as e:
        print("Text-to-speech engine is unavailable on this system.")
        print(f"Reason: {e}")
        print("Install pyttsx3 (pip install pyttsx3) and a system speech engine")
        print("(espeak on Linux, SAPI5 on Windows, NSSpeechSynthesizer on macOS), then try again.")
        return None


def speak(engine, text, rate=175, voice_index=0):
    voices = engine.getProperty('voices')
    if voices and 0 <= voice_index < len(voices):
        engine.setProperty('voice', voices[voice_index].id)
    engine.setProperty('rate', rate)
    engine.say(text)
    engine.runAndWait()


def main():
    print("Text to Speech")
    engine = get_engine()
    rate = 175
    if engine is None:
        print("\nFallback mode: text will be printed instead of spoken.")
    while True:
        print("\nOptions: [1] Type text  [2] Read a file  [3] Set rate  [q] Quit")
        choice = input("Choose: ").strip().lower()
        if choice == 'q':
            break
        if choice == '1':
            text = input("Enter text: ").strip()
        elif choice == '2':
            path = input("File path (blank = sample.txt): ").strip() or "sample.txt"
            try:
                with open(path, encoding="utf-8") as f:
                    text = f.read()
            except OSError as e:
                print(f"Could not read file: {e}")
                continue
        elif choice == '3':
            raw = input("Rate in words per minute (default 175): ").strip()
            if raw.isdigit():
                rate = int(raw)
                print(f"Rate set to {rate}.")
            continue
        else:
            print("Unknown option.")
            continue
        if not text:
            print("Nothing to speak.")
            continue
        if engine is None:
            print("[Would speak]:", text)
        else:
            speak(engine, text, rate=rate)


if __name__ == "__main__":
    main()
