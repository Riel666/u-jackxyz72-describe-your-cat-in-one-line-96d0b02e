"""Write ONE line, at most 200 characters, describing your cat: how it looks, how it acts, what it has done, to /output/entry.txt.

One exact detail: the 4 a.m. laptop ritual and the treat cupboard he already opens himself."""

import os

LINE = "Milo, my grey tabby, sleeps on my laptop at 4 a.m., knocks my glasses off the desk, then sits on my chest staring until I open the treat cupboard he already opens himself."

MAX_CHARS = 200


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
