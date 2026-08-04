from __future__ import annotations

import asyncio
import httpx

RETRYABLE = {408, 425, 429, 500, 502, 503, 504}

async def enrich_reference(
    client: httpx.AsyncClient,
    reference: str,
    semaphore: asyncio.Semaphore,
) -> dict[str, object]:
    async with semaphore:
        response = await client.get(
            f"https://example.test/enrichment/{reference}",
            timeout=5.0,
        )
        if response.status_code in RETRYABLE:
            raise RuntimeError(f"Transient enrichment failure: {response.status_code}")
        response.raise_for_status()
        data = response.json()
        if not isinstance(data, dict):
            raise ValueError("Enrichment response must be an object.")
        return data
