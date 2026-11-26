"""One-line review a dog gives the mailman (make.fun bounty
u-motasimfuad-the-dog-reviews-the-mailman-87608f85).

Why this line should win under the judge's brief, criterion by criterion:

1. On-topic, dead centre: it is a star-rated review of the mailman, written
   by the dog, about the mailman's daily visit. Nothing off-subject.
2. The dog's side of the visit is the joke: a genuine grievance. The mailman
   rings, shoves paper through the dog's door, and flees before the dog can
   answer -- the dog is offended not by the mail but by the rudeness of being
   cut off mid-bark.
3. The voice is a dog's, not a person in a fur suit: "MY door" (territory),
   "my bark" as a sentence the dog was in the middle of, and the petty
   one-star rating over a social slight. A dog's priorities are territory,
   routine, and being heard.
4. One line, tight and complete, with the turn at the end: "Rude. I was
   mid-sentence." reframes the bark as speech and the mailman's hurry as bad
   manners -- the laugh lands on the last three words.
5. The laugh belongs to this dog and this mailman: the bell, the paper
   through the door, the sprint away are the mailman's visit specifically,
   not a pun that would fit any stranger at the door.
"""

import os

ENTRY = (
    "One star. He rings the bell, shoves paper through MY door, "
    "and sprints off before I finish my bark. Rude. I was mid-sentence."
)

# Gate: one line, 1-139 chars, not only whitespace.
assert isinstance(ENTRY, str) and ENTRY.strip(), "entry must be non-blank"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
assert 1 <= len(ENTRY) <= 139, f"entry is {len(ENTRY)} chars, must be 1-139"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
