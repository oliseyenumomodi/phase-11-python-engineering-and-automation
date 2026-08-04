from __future__ import annotations

import hashlib
from pathlib import Path
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

from .idempotency import IdempotencyStore
from .processing import process_csv

app = FastAPI(title="Business Process Automation Suite", version="1.0.0")
store = IdempotencyStore()

class ProcessRequest(BaseModel):
    input_path: str = Field(min_length=1)

@app.get("/health")
def health() -> dict[str, object]:
    return {"ok": True}

@app.post("/process")
def process_endpoint(
    request: ProcessRequest,
    idempotency_key: str = Header(min_length=8),
) -> dict[str, object]:
    path = Path(request.input_path)
    fingerprint = hashlib.sha256(str(path.resolve()).encode()).hexdigest()

    try:
        previous = store.resolve(idempotency_key, fingerprint)
    except ValueError as error:
        raise HTTPException(status_code=409, detail=str(error)) from error

    if previous is not None:
        return previous

    if not path.exists() or not path.is_file():
        raise HTTPException(status_code=404, detail="Input file not found.")

    result = process_csv(path)
    response = {
        "accepted": len(result.accepted),
        "rejected": len(result.rejected),
        "totalAmount": str(result.total_amount),
    }
    return store.save(idempotency_key, fingerprint, response)
