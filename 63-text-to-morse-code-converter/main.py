MORSE_CODE_DICT = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---', '3': '...--', '4': '....-',
    '5': '.....', '6': '-....', '7': '--...', '8': '---..', '9': '----.',
    '.': '.-.-.-', ',': '--..--', '?': '..--..', '!': '-.-.--',
    '/': '-..-.', '(': '-.--.', ')': '-.--.-', '&': '.-...', ':': '---...',
    ';': '-.-.-.', '=': '-...-', '+': '.-.-.', '-': '-....-', '@': '.--.-.',
}
REVERSE_DICT = {v: k for k, v in MORSE_CODE_DICT.items()}


def encode(text):
    words = []
    for word in text.upper().split():
        codes = [MORSE_CODE_DICT[ch] for ch in word if ch in MORSE_CODE_DICT]
        if codes:
            words.append(' '.join(codes))
    return ' / '.join(words)


def decode(morse):
    words = []
    for word in morse.strip().split(' / '):
        letters = [REVERSE_DICT.get(code, '?') for code in word.split()]
        words.append(''.join(letters))
    return ' '.join(words)


def main():
    print("Text to Morse Code Converter")
    print("Type 'quit' to exit.\n")
    while True:
        choice = input("Encode (e) or Decode (d)? ").strip().lower()
        if choice in ('quit', 'q'):
            break
        if choice == 'd':
            text = input("Enter Morse code (letters by spaces, words by ' / '): ")
            if text.strip().lower() == 'quit':
                break
            print("Decoded:", decode(text))
        else:
            text = input("Enter text to encode: ")
            if text.strip().lower() == 'quit':
                break
            print("Morse:", encode(text))
        print()


if __name__ == "__main__":
    main()
