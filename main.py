"""Write a short pie-theft story to the make.fun entry file."""
from pathlib import Path


def main():
    fragments = [
        "Maya, at 6:04 I guarded that pie from ",
        "three humans and the cat; by 6:09 my ",
        "crumb sensor confessed — I was not the guard, ",
        "I was the thief.",
    ]
    text = "".join(fragments)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(text) <= 160, len(text)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
