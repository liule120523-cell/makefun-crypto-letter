import os
from pathlib import Path

LETTER = """Hey,

I know that sick, quiet feeling after you hit send and realize something is wrong — refreshing the wallet as if staring might undo it. I have sat there too, ashamed of a mistake that took two seconds.

Here is the one thing it taught me: make your first move small enough to survive being wrong. A tiny test send, a position you can afford to lose — not because you are timid, but because you are learning in a place that charges tuition.

You paid some today. It does not make you careless or finished; it makes you someone who now knows where the edge is. Rest, write down what happened, and come back slower. I will be here.

— me
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = LETTER if LETTER.endswith("\n") else LETTER + "\n"
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
