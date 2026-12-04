from pathlib import Path

ENTRY = "I didn't drop your call — I saw your boss's face freeze mid-sentence and decided mercy was faster than bandwidth."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")
