"""Cold-email subject-line formula entry (round-3 polish).

Brief: one reusable fill-in subject-line formula plus one filled
example, under 40 words in total, written to /output/entry.txt
(1-280 characters). Judged pairwise on practicality, specificity,
reusability and craft; the example must follow the formula exactly.

Round history that shapes this draft: a calm peer-proof line placed
far better than an aggressive "leak / close it" rewrite, so this
round returns to calm peer proof, sharper and fresher, with no
threat, no leak framing and no hard close.

Three original candidates drafted in this session:

1. "[Peer firm] cut [pain] by [N%] in [time] - worth a look, [Name]?"
   Example: "Harbor Dental cut no-shows by 31% in 6 weeks - worth a
   look, Maya?" Rejected: clean and calm, but percentage-cut peer
   proof is the angle every entrant reaches for, and "worth a look"
   is a soft close the reader has seen a thousand times.

2. "[Peer] in [city] added [N] [result] without [extra cost] - how?"
   Example: "Northgate Physio in Leeds added 214 bookings without
   extra receptionists - how?" CHOSEN: a named peer in a named
   city, one concrete count instead of a round percentage, and the
   twist lands in the last slots - growth with no extra cost -
   before a one-word curiosity gap. Five obvious slots, refilled
   for any local service, clinic, gym, salon or trades firm.

3. "What [peer] changed before [metric] rose [N%] - [2-min note]?"
   Example: "What Fernwood Hotels changed before direct bookings
   rose 18% - 2-min note?" Rejected: the curiosity is real, but
   "what X changed" hides the result until the metric slot, the
   slots are less obvious to refill, and the note offer reads as
   a pitch rather than proof.

The chosen line keeps the template shape visible inside the entry
itself, and the example fills every slot in the same order with
the same fixed words, so a sales team can reuse it verbatim for a
different peer, city, count, result and avoided cost.
"""

import os

FORMULA = "[Peer] in [city] added [N] [result] without [extra cost] — how?"
EXAMPLE = (
    "Northgate Physio in Leeds added 214 bookings "
    "without extra receptionists — how?"
)

ENTRY = f"Formula: {FORMULA}\nExample: {EXAMPLE}"


def check(entry: str) -> None:
    """Fail loudly rather than ship an entry outside the brief."""
    words = len(entry.replace("—", " ").split())
    assert words < 40, f"entry is {words} words, brief allows under 40"
    assert 1 <= len(entry) <= 280, f"entry is {len(entry)} characters"
    assert entry.strip(), "entry must not be only white space"


def main() -> None:
    check(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
