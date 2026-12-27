from pathlib import Path

kale_line = "You bought kale for the new you, left it to wilt for the real you, then ate my cheese at 2 a.m. standing in my light like a raccoon with a grocery list."
kale_path = Path("/output/entry.txt")
kale_path.parent.mkdir(parents=True, exist_ok=True)
kale_path.write_text(kale_line.strip())
