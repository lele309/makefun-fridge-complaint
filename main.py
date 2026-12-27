from pathlib import Path

fridge_voice_line = "You call me empty, then stand in my light at 2 a.m. eating shredded cheese like a raccoon reviewing its life choices."
fridge_voice_path = Path("/output/entry.txt")
fridge_voice_path.parent.mkdir(parents=True, exist_ok=True)
fridge_voice_path.write_text(fridge_voice_line.strip())
