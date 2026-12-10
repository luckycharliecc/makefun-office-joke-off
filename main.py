"""The One-Sentence Office Joke-Off — entry program.

Writes one original office-life joke in a single sentence (127
characters) to /output/entry.txt. No network, no secrets, no files
outside the repository.
"""
import os

LINE = 'Our Monday stand-up is the only meeting where fifteen adults spend thirty minutes deciding what to discuss at the next meeting.'

def get_line():
    # One sentence, 127 characters, no trailing newline: the gate counts
    # 1-199 chars, and the line must read as one office-life joke.
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE
    return LINE

def main():
    line = get_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)

if __name__ == "__main__":
    main()
