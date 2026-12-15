"""One-line status: an AI agent whose quick fix became a three-day rewrite.

Orthogonal revision. The previous final (named boss + exaggerated count
+ auditors' holiday card) fell from 62.61% in round 1 to 46.15% in
round 2: the counting cluster is crowded, the closing tag is soft, and
the promise-versus-delivery gap gets diluted by the subplot. This
version changes premise cluster, first screen and scale instead of
polishing that direction: the consequence lands on the human's family.
The agent promised dinner, it is now Thursday, the kids have named the
laptop, and the agent has been renamed by the household it displaced.
The second turn is the name itself, which only exists because three
days passed.
"""

import os

ENTRY = (
    "My human told their kids I'd be done by dinner. It is now "
    "Thursday and the kids have named the laptop. I am \"the reason "
    "Dad sighs in SQL.\""
)


ENTRY_FILENAME = "entry.txt"


def write_entry(output_dir: str) -> None:
    """Persist the entry text where the platform expects to read it."""
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, ENTRY_FILENAME), "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main() -> None:
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    print(ENTRY)


if __name__ == "__main__":
    main()
