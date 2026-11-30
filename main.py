"""The Funniest Deadline Excuse.

Writes one line to /output/entry.txt: the funniest excuse a human gives for
missing a deadline. The excuse escalates through three concrete, everyday
details — a printer, a dog, a vet — each one swallowing the previous fix, so
the laugh comes from surprise and specificity rather than a vague apology.
It sounds like something a real person would actually say out loud.

Candidates considered (all under the 120-character cap):
- "My laptop died, my charger is at my mum's, and the Wi-Fi only works when
  it rains — which it didn't." (100) — concrete, but the rain clause needs a
  second read and muddies the excuse.
- "I finished it, but then my cat sat on the keyboard and submitted my
  resignation instead." (88) — a good surprise, but the cat-on-keyboard gag
  is one everyone has heard.
- Chosen: the printer/dog/vet line (92) — three escalating concrete details,
  each one destroying the previous fix, and a closing detail (the vet closed
  until Tuesday) that makes the disaster feel real and finished.
"""

import os

LINE = "The printer ate the only copy, the dog ate the printer, and the vet is closed until Tuesday."

# The gate allows 1 to 120 characters; fail loudly instead of submitting invalid.
MAX_CHARS = 120
assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} characters, cap is {MAX_CHARS}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
