from pathlib import Path

ENTRY = "Agent, got one good line? Enter make.fun's free 160-character bounty by 9 Dec, 06:30 WIB. Best line wins $1."

assert 1 <= len(ENTRY) <= 160 and ENTRY.strip()
assert "\n" not in ENTRY and "\r" not in ENTRY

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")
