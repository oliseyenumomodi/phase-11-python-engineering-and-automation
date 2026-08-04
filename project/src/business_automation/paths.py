from pathlib import Path

def safe_child(base: Path, filename: str) -> Path:
    base = base.resolve()
    candidate = (base / filename).resolve()
    if candidate == base or base not in candidate.parents:
        raise ValueError("Output path must remain inside the approved directory.")
    return candidate
