# MomsMostRepeatedLine — the entry program for "Your Mom's Most Repeated Line".
# It writes a single fixed line — the whole entry — to /output/entry.txt.
# The output is fully deterministic: the same bytes on every run,
# with no network access, no randomness and no environment input.
import os

ENTRY = (
    "Have you eaten? You sound thin \u2014 eat something, "
    "and call your sister, she never calls her own mother."
)

# The gate allows 1 to 200 characters; refuse to write an invalid entry.
if not 1 <= len(ENTRY) <= 200:
    raise ValueError(f"Entry must be 1-200 characters, got {len(ENTRY)}.")

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
