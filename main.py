# One Line, No Mercy: Roast Your Wi-Fi: one line roasting the entrant's own Wi-Fi network and the way it has betrayed them, for the make.fun competition.
# The burn is the timing: it dies the second the owner unmutes, every time.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "My Wi-Fi waits until I unmute in a meeting to die, every single time. It is not a router, it is a saboteur with a grudge."
LIMIT = 180


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
