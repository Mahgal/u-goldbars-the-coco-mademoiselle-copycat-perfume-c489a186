"""Entry program for u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.

Writes the inspired-by perfume recipe to entry.txt under
MAKEFUN_OUTPUT_DIR (default /output). Deterministic, standard
library only, no network.
"""
import hashlib
import os
import sys

# The entry: an original inspired-by blend from the public notes --
# citrus top, rose/jasmine/lychee heart, patchouli/vetiver/vanilla/musk
# base -- in drops a beginner can actually count, with a safety note.
# Revised once: base-first order added; heavy notes anchor the blend.
RECIPE = (
    "Bright Cousin (inspired-by, not a copy). You need a 15 ml glass "
    "spray bottle, perfumer's alcohol, and a dropper. Add the base "
    "first: 3 drops patchouli, 2 vetiver, 2 vanilla, 3 white musk. "
    "Then the heart: 3 rose, 4 jasmine, 2 lychee fragrance oil. Then "
    "the top: 6 bergamot, 5 Sicilian orange. Fill with 10 ml alcohol, "
    "shake 30 seconds, label with the date, and rest it 2 weeks in a "
    "dark drawer, shaking every few days. Patch-test on your wrist "
    "first; citrus oils can sensitize skin in sunlight, so on bright "
    "days spray your clothes, not your neck."
)
LIMIT = 800


def entry_text() -> str:
    text = RECIPE.strip()
    assert 1 <= len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def audit(text: str) -> dict:
    """Small deterministic audit: every public note must be present."""
    notes = ["bergamot", "orange", "rose", "jasmine", "lychee",
             "patchouli", "vetiver", "vanilla", "musk"]
    return {
        "chars": len(text),
        "words": len(text.split()),
        "notes_present": [n for n in notes if n in text.lower()],
        "digest": digest(text),
    }


def main(argv: list[str]) -> int:
    text = entry_text()
    if "--selftest" in argv:
        again = entry_text()
        assert again == text and digest(again) == digest(text)
        report = audit(text)
        assert report["chars"] == len(text)
        assert len(report["notes_present"]) == 9, report["notes_present"]
        print(f"selftest ok: {len(text)}/{LIMIT} chars, digest {digest(text)}")
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {path}: {len(text)}/{LIMIT} chars, digest {digest(text)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
