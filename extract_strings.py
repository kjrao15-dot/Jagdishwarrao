
import sys
import re

def extract_strings(filename, min_len=4):
    with open(filename, "rb") as f:
        data = f.read()
    # Regex to find contiguous printable ASCII characters
    # optimizing for common text
    text = data.decode("latin-1", errors="ignore")  # .doc is often older encoding or just bytes
    # But better to just find ascii sequences
    strings = re.findall(rb"[\x20-\x7E]{" + str(min_len).encode() + rb",}", data)

    with open("decoded_resume.txt", "w", encoding="utf-8") as out:
        for s in strings:
            out.write(s.decode("ascii") + "\n")

if __name__ == "__main__":
    extract_strings("Jagdish_Resume.doc")

