# Built in a fresh post-anchor session.
from pathlib import Path

LINE = "I sneezed at my desk and got three 'bless you' Slack DMs, the most conversation we've had all quarter."


def main() -> None:
    line = LINE.strip()
    if not line:
        raise ValueError("entry line must not be blank")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry line must be 1..199 characters, got {len(line)}")

    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
