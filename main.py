from pathlib import Path

prompt = (
    "Show [subject]. Light it through a torn blind. "
    "Let one small notch of light cut into the shadow's straight edge."
)
detail = "A small notch of light in a straight shadow edge."
assert len(prompt) <= 140
assert all(line.strip() and line.splitlines() == [line] for line in (prompt, detail))

if __name__ == "__main__":
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(f"{prompt}\n{detail}\n", encoding="utf-8")
    output.chmod(0o644)
