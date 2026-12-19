"""One-line entry: a house cat's formal resignation letter.

The joke treats living with a human as a job with terms of
employment. It opens in the coolly polite register of a real
resignation memo, then itemises the grievances a cat would
actually file: the 6 a.m. yowling reframed as unpaid overtime,
and every closed door as a workplace violation (a cat's oldest
complaint). The closing demand, severance payable in tuna, keeps
the formal HR language while landing the cat-specific punchline.
At 24 words it stays inside the 25-word cap.
"""

import os

LINE = (
    "Please accept my resignation: the 6 a.m. yowling was unpaid "
    "overtime, every closed door was a workplace violation, and "
    "severance is payable in tuna."
)


def main():
    # Guards: fail loudly here rather than write a malformed entry.
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE.split()) <= 25, "entry must be at most 25 words"
    assert LINE.strip(), "entry must not be only white space"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
