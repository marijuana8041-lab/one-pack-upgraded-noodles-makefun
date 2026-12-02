"""make.fun entry: One Pack, One Seriously Upgraded Bowl.

Writes the best upgraded recipe for a single pack of instant noodles,
at most 1000 characters, to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

ENTRY = (
    "Upgraded One-Pack Noodles\n"
    "1 pack instant noodles, 1 egg, 2 spring onions, 1 tsp sesame oil, 1 tbsp soy sauce, chilli flakes, half a lime.\n"
    "Boil the noodles 2 minutes, drain, keep 3 tbsp of the broth. Fry the egg sunny-side up in the sesame oil.\n"
    "Toss the noodles with soy sauce, broth and chilli flakes until glossy. Top with the egg, sliced spring onions and a squeeze of lime.\n"
    "Tips: (1) Undercook the noodles by 30 seconds \u2014 they finish in the sauce and stay springy. (2) A knob of butter instead of sesame oil makes it richer. (3) The runny yolk is the sauce \u2014 break it at the table, not in the pan."
)

MAX_CHARS = 1000


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
