"""Save the Burnt Rice: exactly three short rescue steps.

Deterministic, standard library only, no network. Writes the entry text
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

STEPS = [
    "1. Off the heat, lid on, rest 5 minutes. No stirring, or the scorch climbs.",
    "2. Spoon only the pale top into a warm bowl, stopping above the brown crust. Never scrape.",
    "3. Cover with a damp towel 5 minutes; steam lifts the burnt smell, grains stay fluffy.",
]

ENTRY = "\n".join(STEPS)


def main() -> None:
    assert len(STEPS) == 3, "exactly three steps required"
    assert all(step.startswith(f"{i}. ") for i, step in enumerate(STEPS, 1))
    assert 1 <= len(ENTRY) <= 280, f"entry must be 1-280 chars, got {len(ENTRY)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
