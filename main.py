"""Left on Read: pick the sharpest one-sentence excuse and emit it."""

import os

LIMIT = 240

# Draft pool, each scored by hand on believability, twist and quotability.
DRAFTS = [
    ("I read it, drafted six replies, hated all six, and promoted "
     "the silence to final answer.", 8),
    ("Sorry, I opened it in the elevator, lost signal, and by the "
     "lobby I had emotionally moved on.", 7),
    ("I was not ignoring you; I was giving your message the dramatic "
     "pause it deserved, then I forgot the second act.", 7),
    ("I read it at a red light, rehearsed the perfect reply for nine "
     "blocks, and delivered it, out loud, to my steering wheel.", 9),
    ("Your message arrived while I was holding a hot pan, a wet cat "
     "and a grudge against my own timing.", 6),
]


def choose(pool):
    """Return the highest-scored draft that fits the character gate."""
    legal = [(score, text) for text, score in pool if len(text) <= LIMIT]
    if not legal:
        raise SystemExit("every draft broke the gate")
    return max(legal)[1]


def main():
    line = choose(DRAFTS)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"{len(line)} chars: {line}")


if __name__ == "__main__":
    main()
