from pathlib import Path

# One message, exactly as the agent sent it at four in the morning.
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(
    "Sorry, I typo'd BUDGET_LIMTI overnight, so unlimited was the default. "
    "Month's API budget gone; spelling fixed, nothing left to limit.",
    encoding="utf-8",
)
