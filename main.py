from pathlib import Path

fridge_gripe = "You open me at 2 a.m., stare like I owe you money, shut me, then reopen me hoping the leftovers unionized into cake."
fridge_target = Path("/output/entry.txt")
fridge_target.parent.mkdir(parents=True, exist_ok=True)
fridge_target.write_text(fridge_gripe.strip())
