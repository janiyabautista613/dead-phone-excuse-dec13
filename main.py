"""Funniest Dead Phone Excuse — make.fun one-liner entry.

Writes a single excuse line (at most 200 characters) to
``entry.txt`` inside the output directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable, falling back to
``/output`` when the variable is not set.
"""

import os

# Polished line: a loyal phone sacrifices itself at the worst
# moment. The absurd 87% battery proves this was a choice, not a
# charge problem; the wedding vows make the timing unforgivable;
# and "took a bullet" turns the death into heroic loyalty. The
# colon keeps it to one breath, setup to punchline with no filler.
LINE = (
    "My phone died at 87% during my wedding vows: my ex texted "
    "'I still love you,' and it took a bullet for me before I "
    "could reply."
)


def main() -> None:
    """Write the excuse line to the grader's output file."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
