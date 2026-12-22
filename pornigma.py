#!/usr/bin/env python3
import string

ALPHABET = string.ascii_uppercase

ROTOR = "EKMFLGDQVZNTOWYHXUSPAIBRCJ"
REFLECTOR = "YRUHQSLDPXNGOKMIEBFZCWVJAT"


BANNER = r"""  ____  ____  ____  _   ______________  ______
   / __ \/ __ \/ __ \/ | / /  _/ ____/  |/  /   |
  / /_/ / / / / /_/ /  |/ // // / __/ /|_/ / /| |
 / ____/ /_/ / _, _/ /|  // // /_/ / /  / / ___ |
/_/    \____/_/ |_/_/ |_/___/\____/_/  /_/_/  |_|
"""
print(BANNER)
print("Welcome to Pornigma, a decode and encode tool made by Akira based on Enigma!")

def step_rotor(pos):
    return (pos + 1) % 26


def enigma_char(ch, pos):
    if ch not in ALPHABET:
        return ch, pos

    pos = step_rotor(pos)

    idx = (ALPHABET.index(ch) + pos) % 26
    ch = ROTOR[idx]

    idx = (ALPHABET.index(ch) - pos) % 26
    ch = REFLECTOR[idx]

    idx = (ALPHABET.index(ch) + pos) % 26
    ch = ALPHABET[ROTOR.index(ALPHABET[idx])]

    final_idx = (ALPHABET.index(ch) - pos) % 26
    return ALPHABET[final_idx], pos


def run_enigma(text, start_pos=0):
    text = text.upper()
    pos = start_pos % 26
    result = []

    print(f"\n--- Vị trí Rotor ban đầu: {pos} ---")
    for ch in text:
        out_ch, new_pos = enigma_char(ch, pos)
        if ch in ALPHABET:
            print(f"{ch} (rotor {pos}->{new_pos}) => {out_ch}")
            pos = new_pos
        result.append(out_ch)

    return "".join(result)


if __name__ == "__main__":
    msg = input("Nhập thông điệp: ")
    try:
        pos = int(input("Nhập vị trí bắt đầu của Rotor (0-25): "))
    except ValueError:
        print("Vui lòng nhập số nguyên từ 0 đến 25, mặc định dùng 0.")
        pos = 0
    output = run_enigma(msg, pos)
    print(f"\nKết quả: {output}")


  


def encode_morse(text: str) -> str:
    encoded = []
    for ch in text.upper():
        if ch == ' ':
            encoded.append('/')
        elif ch in MORSE_MAP:
            encoded.append(MORSE_MAP[ch])
        else:
            encoded.append(ch)
    return ' '.join(encoded)


def is_morse(text: str) -> bool:
    allowed = {'.', '-', '/', ' '}
    return bool(text.strip()) and set(text).issubset(allowed) and any(c in '.-' for c in text)




CUSTOM_MORSE = {
    'A': '..-',   'B': '-.-', 'C': '--', 'D': '.-.',  'E': '...',
    'F': '--.', 'G': '-.--',  'H': '-.-.-', 'I': '-..-',   'J': '-...-',
    'K': '.--.',  'L': '-....', 'M': '-...--',   'N': '.-.-',   'O': '---',
    'P': '-..-.', 'Q': '---.', 'R': '--.-.',  'S': '--...--',  'T': '-.',
    'U': '....-',  'V': '...-', 'W': '.--',  'X': '-.......-', 'Y': '-.-..-',
    'Z': '-......--',
    ' ': '/'     
}

def morse_encode(text, morse_map=CUSTOM_MORSE):
    encoded = []
    for ch in text.upper():
        if ch == " ":
           encoded.append("/")
        elif ch in morse_map:
            encoded.append(morse_map[ch])
        else:
            encoded.append(ch)
    return " ".join(encoded)

use_morse = input("Tráng thêm lớp Morse tự chế? (y/n):").strip().lower()
if use_morse == "y":
   morse_output = morse_encode(output)
   print(morse_output)
