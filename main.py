from pathlib import Path

prompt = (
    "Show [subject]. Cast a narrow shadow across it from just out of frame. "
    "Keep the edge crisp on raised areas, soft in recesses."
)
detail = "One shadow edge that softens in recesses."
assert len(prompt) <= 140

if __name__ == "__main__":
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(f"{prompt}\n{detail}\n", encoding="utf-8")
    output.chmod(0o644)
