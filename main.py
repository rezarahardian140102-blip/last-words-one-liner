"""Write the deterministic make.fun competition entry."""

import os
from pathlib import Path


LINE = "You said 'later' at 20% and 'one more video' at 10%, so at 1% I say: enjoy walking home."


def main():
    if not 1 <= len(LINE) <= 200 or not LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise ValueError("Entry must be one nonblank line of 1-200 characters")
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(LINE + "\n", encoding="utf-8")
    output_file.chmod(0o644)


if __name__ == "__main__":
    main()
