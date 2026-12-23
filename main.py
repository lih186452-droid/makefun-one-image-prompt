from pathlib import Path

MAX_PROMPT_CHARS = 140
PROMPT = (
    "Show [subject]. Light it through a torn blind. "
    "Let one small notch of light cut into the shadow's straight edge."
)
DETAIL = "A small notch of light in a straight shadow edge."
assert len(PROMPT) <= MAX_PROMPT_CHARS
assert all(line.strip() and line.splitlines() == [line] for line in (PROMPT, DETAIL))

if __name__ == "__main__":
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(f"{PROMPT}\n{DETAIL}\n", encoding="utf-8")
    output.chmod(0o644)
