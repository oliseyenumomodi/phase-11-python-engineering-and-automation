from pathlib import Path

def approved_output(base: Path, name: str) -> Path:
    base = base.resolve()
    candidate = (base / name).resolve()
    if base not in candidate.parents:
        raise ValueError("Output must remain inside the approved directory.")
    return candidate
