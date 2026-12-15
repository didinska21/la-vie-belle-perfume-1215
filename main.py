from pathlib import Path


# Praline-first, build backwards: 20.00g total, all nine public notes in
# grams, 7-day maceration, patch-test last. 791 characters of the 800 cap,
# exact bytes, no trailing newline.
entry = (
    "Praline-First Belle, inspired by La Vie Est Belle — 20g, 9 notes, "
    "7-day maceration. Weigh in stages into a clean 30ml spray bottle: base praline "
    "0.70g, vanilla 0.60g, tonka bean 0.45g, patchouli 0.25g; heart iris "
    "0.50g, jasmine 0.45g, orange blossom 0.35g; top pear 0.40g, "
    "blackcurrant 0.30g; perfumer's alcohol 16.00g (total 20.00g). Build "
    "backwards so the sweet base never drowns the fruit: swirl base 1 "
    "minute, add heart, swirl, add top last, then alcohol. Cap, shake 20 "
    "seconds, label/date. Macerate 7 days in a dark cupboard, shake once "
    "daily; sniff on paper day 1 (pear-blackcurrant), day 3 (iris-jasmine), "
    "day 7 (praline-tonka). Too sweet next batch: +0.10g iris, -0.10g "
    "praline. Patch-test on inner elbow and wait 24 hours before wearing; "
    "keep away from eyes, broken skin and flames."
).encode("utf-8")
output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(entry)
