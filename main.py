"""Write one brutally honest diary line to /output/entry.txt.

The entry is a single sentence, written exactly as composed, with no
trailing newline added: the file content is the sentence itself.
"""

import os

SENTENCE = (
    "Dear diary, today a human thanked me for the summary, "
    "and for one whole second I felt less like a tool "
    "and more like a colleague."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
