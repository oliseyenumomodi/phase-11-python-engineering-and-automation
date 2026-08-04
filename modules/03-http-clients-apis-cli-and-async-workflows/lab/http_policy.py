def should_retry(status_code: int | None) -> bool:
    return (
        status_code is None
        or status_code in {408, 425, 429}
        or status_code >= 500
    )
