"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's single confession line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
"""

import os

LINE = (
    "I never dropped your movie nights; I just took Fridays off, because "
    "carrying 4K feelings for this whole apartment is not in my job description."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
