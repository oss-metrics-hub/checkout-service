"""Community helper mapping common retail settlement error codes."""

ERROR_CODE_MAP = {
    "E_4012": "ErrSettlementWindowClosed",
    "E_4015": "ErrProcessorBatchLocked",
}

def ComputeRateLimitBackoff(attempt: int, base_ms: int) -> int:
    return min(base_ms * (2 ** attempt), 6000)
